"""Submit the complete benchmark suite to Slurm through CopperBench."""

import argparse
import csv
import json
import os
import shlex
import subprocess
import sys
import tempfile
from datetime import datetime
from pathlib import Path

from experiments.collect import collect, manifest_keys, result_key
from experiments.grounding import ungroundable
from experiments.ipc.unsat.scaled.generate import proved_by
from experiments.report import best_classes
from experiments.run import (
    ABSTRACTION_PREFIX,
    DEFAULT_TIMEOUT,
    LARGEST_CLASS,
    MANIFEST_NAME,
    MODES,
    PROJECT_ROOT,
    RESULTS_DIR,
    class_key,
)
from core.integrations.paths import PARTIAL_GROUNDING_TRANSLATOR
from experiments.tracks import DEFAULT_TRACK, TRACKS, has_other_status, is_domain_file
from scripts.setup import ARTIFACTS, ROOT as SETUP_ROOT
from scripts.utils.arguments import find_domain

DEFAULT_MEMORY_LIMIT = 8 * 1024
# One CPU generation, so wall-clock times are comparable across a whole run. The
# "any" partition is not: it spans broadwell and sunnycove, and caps a job at one
# hour, which silently bounds the timeout.
DEFAULT_PARTITION = "broadwell"
DEFAULT_SOURCE = TRACKS[DEFAULT_TRACK].source


def main():
    parser = _argument_parser()
    args = parser.parse_args()

    # Each of these combinations would run, but one of its flags would change nothing.
    if args.best_class_of and args.classes == "all":
        parser.error("--best-class-of picks one class per problem, so it cannot run with --classes all")
    retry_ignores = [
        flag
        for flag, value in (
            ("--modes", args.modes),
            ("--domains", args.domains),
            ("--problems", args.problems),
            ("--best-class-of", args.best_class_of),
            ("--classes all", args.classes == "all"),
            ("--skip-existing", args.skip_existing),
        )
        if value
    ]
    if args.retry_missing and retry_ignores:
        parser.error(f"--retry-missing resubmits exactly what the run lacks, so drop {', '.join(retry_ignores)}")

    if args.retry_missing:
        # Exactly what the earlier run never got back, on its track and with the classes it submitted.
        track_name, missing = _missing_results(args.retry_missing)
        modes = sorted({mode for _domain, _problem, mode, _class in missing})
        domains = sorted({domain for domain, _problem, _mode, _class in missing})
        best = None
    else:
        track_name, missing = _track_name(args, parser), None
        modes = args.modes or TRACKS[track_name].modes
        domains = args.domains
        best = best_classes(TRACKS[track_name].results_file) if args.classes == "best" else None

    track = TRACKS[track_name]
    unknown = sorted(set(modes) - set(track.modes))
    if unknown:
        parser.error(f"{track_name} has no mode {', '.join(unknown)}; it runs {', '.join(track.modes)}")

    tasks = list(
        _benchmark_tasks(
            benchmarks_dir=track.benchmarks_dir,
            suite=track.suite,
            runnable=track.runnable(),
            modes=modes,
            domains=domains,
            problems=args.problems,
            class_ids=None if args.classes == "largest" else track.class_ids(),
            best=best,
            best_of=args.best_class_of,
            ungroundable=ungroundable(track_name) if args.groundable else None,
            proved=proved_by(TRACKS[track.base_track].results_file, modes) if track.base_track else None,
        )
    )

    if missing is not None:
        tasks = _only(tasks, missing)
    if args.skip_manifests:
        tasks = _not_submitted(tasks, args.skip_manifests)
    if args.skip_existing:
        tasks = _not_collected(tasks, track.results_file)

    _check_worktree_is_built()
    if not tasks:
        raise SystemExit(
            f"No problems found under {track.benchmarks_dir}. "
            "A worktree made without new-worktree.sh leaves the benchmark submodule empty."
        )

    if not args.dry_run:
        _set_aside_results_dir()
        _write_manifest(tasks, track=track_name)

    with tempfile.TemporaryDirectory(prefix="apf-copperbench-") as definition_dir:
        config_file = _write_copperbench_config(
            tasks,
            definition_dir=definition_dir,
            partition=args.partition,
            track=track_name,
        )

        if args.dry_run:
            _report_run(tasks, config_file, definition_dir)
            return

        print(f"Submitting {len(tasks)} cluster jobs (one per mode, benchmark problem and class)")
        subprocess.run(["copperbench", str(config_file), "--submit", "bench"], cwd=RESULTS_DIR, check=True)


def _missing_results(results_dir):
    """The track of an earlier run, and the results its manifest expected that never came back."""
    manifest = json.loads((Path(results_dir) / MANIFEST_NAME).read_text(encoding="utf-8"))
    rows = collect(results_dir)
    missing = {(row["domain"], row["problem"], row["mode"], row["class"]) for row in rows if row["status"] == "missing"}

    if not missing:
        raise SystemExit(f"{results_dir} holds every result its manifest expected")
    return manifest["track"], missing


def _only(tasks, missing):
    """Exactly the tasks of the missing results, each with the class it was submitted with."""
    kept = [task for task in tasks if _task_key(task) in missing]
    lost = missing - {_task_key(task) for task in kept}
    if lost:
        raise SystemExit(f"{len(lost)} missing results match no problem of the suite, such as {sorted(lost)[0]}")
    return kept


def _task_key(task):
    mode, domain_name, _domain, problem, class_id = task
    return domain_name, problem.name, mode, class_key(mode, class_id)


def _not_submitted(tasks, manifests):
    """The tasks no earlier run's manifest lists, so that a second run adds to the first."""
    submitted = set()
    for manifest in manifests:
        submitted |= manifest_keys(Path(manifest))

    return [task for task in tasks if _task_key(task) not in submitted]


def _not_collected(tasks, results_file):
    """The tasks the track's results.csv has no row for."""
    with Path(results_file).open(encoding="utf-8", newline="") as stream:
        collected = {result_key(row) for row in csv.DictReader(stream)}

    return [task for task in tasks if _task_key(task) not in collected]


def _track_name(args, parser):
    """The track the arguments name: the question it answers and the source it abstracts."""
    track_name = f"{args.track}/{args.abstraction_source or DEFAULT_SOURCE}"
    if track_name not in TRACKS:
        parser.error(f"no track abstracts {args.abstraction_source} to answer {args.track}")
    return track_name


def _report_run(tasks, config_file, definition_dir):
    """Print what a submission would send, so a submit-side change can be checked for free."""
    definition_dir = Path(definition_dir)
    instances = (definition_dir / "instances.txt").read_text(encoding="utf-8").splitlines()

    print(f"Would submit {len(tasks)} cluster jobs (one per mode, benchmark problem and class)")
    print(config_file.read_text(encoding="utf-8").strip())
    print((definition_dir / "configs.txt").read_text(encoding="utf-8").strip())
    for instance in instances[:3]:
        print(f"  {instance}")
    if len(instances) > 3:
        print(f"  ... and {len(instances) - 3} more")


def _check_worktree_is_built(project_root=PROJECT_ROOT):
    """Refuse to submit from a worktree whose shared build artifacts are missing."""
    # A fresh worktree has none of what setup builds until new-worktree.sh links
    # it in, and a job without it dies long after the queue has drained.
    # Setup cannot build the partial grounder, a private fork, but without it refinement grounds the whole task.
    artifacts = {**ARTIFACTS, "partial grounder": Path(PARTIAL_GROUNDING_TRANSLATOR)}
    missing = []
    for name, path in artifacts.items():
        relative = path.relative_to(SETUP_ROOT)
        if not (Path(project_root) / relative).exists():
            missing.append(f"  {name} ({relative})")

    if missing:
        raise SystemExit("Nothing to run with; this worktree is missing:\n" + "\n".join(missing))


def _set_aside_results_dir(results_dir=RESULTS_DIR):
    """Give the run an empty directory, renaming what the previous one left.

    Until a run is pulled, its results directory is the only copy of it. The
    directory still has to start empty, because collect reads every result
    under it.
    """
    results_dir = Path(results_dir)
    if results_dir.is_symlink() or results_dir.is_file():
        results_dir.unlink()
    elif results_dir.exists():
        if any(results_dir.iterdir()):
            kept = results_dir.with_name(datetime.now().strftime(f"{results_dir.name}-%Y%m%d-%H%M%S"))
            results_dir.rename(kept)
            print(f"Kept the previous results in {kept}")
        else:
            results_dir.rmdir()

    results_dir.mkdir(parents=True)


def _write_manifest(tasks, results_dir=RESULTS_DIR, track=DEFAULT_TRACK):
    """Record every result expected from a submitted benchmark run, and the code that runs it."""
    expected_results = [
        {"domain": domain_name, "problem": problem.name, "mode": mode, "class": class_id}
        for mode, domain_name, _domain, problem, class_id in tasks
    ]

    manifest = {"version": 1, "track": track, "commit": _head_commit(), "expected_results": expected_results}
    path = Path(results_dir) / MANIFEST_NAME
    path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    return path


def _head_commit():
    completed = subprocess.run(
        ["git", "rev-parse", "HEAD"], cwd=PROJECT_ROOT, capture_output=True, text=True, check=True
    )
    return completed.stdout.strip()


def _argument_parser():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--partition", default=DEFAULT_PARTITION, help="Slurm partition to run every task of this run on"
    )
    parser.add_argument(
        "--modes",
        nargs="+",
        choices=MODES,
        help="Ways to solve every problem, one cluster job each, by default every mode of the track",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Build the run definition and print it without submitting, and without touching the results directory",
    )
    parser.add_argument(
        "--domains", nargs="+", help="Submit only these domains of the track's suite, instead of all of them"
    )
    parser.add_argument(
        "--problems", nargs="+", help="Submit only these problem files, named p01.pddl or p01, within each domain"
    )
    parser.add_argument(
        "--skip-manifests",
        nargs="+",
        type=Path,
        help="Leave out every mode, problem and class these earlier runs' manifests list",
    )
    parser.add_argument(
        "--skip-existing",
        action="store_true",
        help="Leave out every mode, problem and class the track's results.csv already has a row for",
    )
    parser.add_argument(
        "--retry-missing",
        type=Path,
        help="Resubmit only the results this earlier run's directory expected and never got, on its own track",
    )
    parser.add_argument(
        "--classes",
        choices=("all", "best", "largest"),
        default="best",
        help="Run abstract modes only on the class each did best with in the track's results, on every class, or on the largest",
    )
    parser.add_argument(
        "--best-class-of",
        choices=[mode for mode in MODES if mode.startswith(ABSTRACTION_PREFIX)],
        help="Run abstract modes only on the class this abstract mode did best with, skipping problems it never ran",
    )
    parser.add_argument(
        "--groundable",
        action="store_true",
        help="Submit concrete modes only on the problems Fast Downward can ground, leaving out its ungroundable list",
    )
    parser.add_argument(
        "--track",
        choices=sorted({track.kind for track in TRACKS.values()}),
        default=TRACKS[DEFAULT_TRACK].kind,
        help="What the run asks of each problem: a plan (sat), an optimal plan (opt), or a proof that none exists (unsat, scaled)",
    )
    parser.add_argument(
        "--abstraction-source",
        choices=sorted({track.source for track in TRACKS.values()}),
        help=f"What the modes through an abstraction collapse, for sat only (default: {DEFAULT_SOURCE})",
    )
    return parser


def _write_copperbench_config(
    tasks,
    definition_dir,
    partition=DEFAULT_PARTITION,
    track=DEFAULT_TRACK,
):
    """Write the files CopperBench needs to submit one job per problem."""
    definition_dir = Path(definition_dir)
    run_name = datetime.now().strftime("run-%Y%m%d-%H%M%S-%f")

    configs_file = definition_dir / "configs.txt"
    instances_file = definition_dir / "instances.txt"
    config_file = definition_dir / "copperbench.json"

    worker = [
        sys.executable,
        "-m",
        "experiments.run",
        "$1",
        "--domain-name",
        "$2",
        "--domain",
        "$3",
        "--problem",
        "$4",
        "--timeout",
        "$timeout",
        "--track",
        track,
        "--class-id",
        "$5",
    ]
    configs_file.write_text(shlex.join(worker) + "\n", encoding="utf-8")

    instances = []
    # CopperBench refuses an instance without every field the worker names, so a job left its largest class names it.
    for mode, domain_name, domain, problem, class_id in tasks:
        instances.append(f"{mode} {domain_name} {domain.resolve()} {problem.resolve()} {class_id or LARGEST_CLASS}")
    instances_file.write_text("\n".join(instances) + "\n", encoding="utf-8")

    config = {
        "name": run_name,
        "configs": configs_file.name,
        "instances": instances_file.name,
        "timeout": DEFAULT_TIMEOUT,
        "mem_limit": DEFAULT_MEMORY_LIMIT,
        "partition": partition,
        "request_cpus": 1,
        "working_dir": os.path.relpath(PROJECT_ROOT, definition_dir),
        "instances_are_parameters": True,
    }
    config_file.write_text(json.dumps(config, indent=2) + "\n", encoding="utf-8")
    return config_file


def _benchmark_tasks(
    benchmarks_dir,
    suite,
    runnable,
    modes=("abs-asp",),
    domains=None,
    problems=None,
    class_ids=None,
    best=None,
    best_of=None,
    ungroundable=None,
    proved=None,
):
    """One task per concrete mode and problem, and per abstract mode, problem and class ID.

    Without class IDs, or for a problem they do not list, an abstract mode
    collapses the largest class only. With the best class of each abstract mode
    and problem, it runs that one class instead, and every class where none is
    known or the best is no longer listed.
    best_of looks the best class up under that mode instead of each mode's own,
    and skips the problem where that mode has none.
    Concrete modes skip the problems listed as ungroundable.
    With the base problems each mode proved, a grown <domain>/size-N problem runs only the modes that proved it.
    """
    if domains is not None:
        unknown = sorted(set(domains) - set(suite))
        if unknown:
            raise SystemExit(f"Not in this track's suite: {', '.join(unknown)}")
        suite = [domain_name for domain_name in suite if domain_name in set(domains)]

    for domain_name in reversed(suite):
        directory = Path(benchmarks_dir) / domain_name
        for problem in sorted(directory.glob("*.pddl")):
            if is_domain_file(problem.name) or has_other_status(problem.name):
                continue
            if runnable is not None and (domain_name, problem.name) not in runnable:
                continue
            if problems is not None and problem.name not in problems and problem.stem not in problems:
                continue

            domain = find_domain(problem)
            for mode in modes:
                if proved is not None and (domain_name.rpartition("/")[0], problem.name) not in proved[mode]:
                    continue
                if not mode.startswith(ABSTRACTION_PREFIX):
                    if ungroundable is None or (domain_name, problem.name) not in ungroundable:
                        yield mode, domain_name, domain, problem, None
                    continue

                listed = (class_ids or {}).get((domain_name, problem.name)) or [None]
                chosen = listed
                best_id = (best or {}).get((domain_name, problem.name, best_of or mode))
                if best_id in listed:
                    chosen = [best_id]
                elif best_of is not None:
                    chosen = []
                for class_id in chosen:
                    yield mode, domain_name, domain, problem, class_id


if __name__ == "__main__":
    raise SystemExit(main())
