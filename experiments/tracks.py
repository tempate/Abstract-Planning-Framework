"""The benchmark tracks: the problems each one runs, the driver that runs them, and where the results go."""

import re
from collections import defaultdict
from dataclasses import dataclass, field
from pathlib import Path

from experiments.htg.opt import suite as htg_opt
from experiments.htg.sat import suite as htg
from experiments.ipc.opt import suite as opt
from experiments.ipc.sat import suite as sat
from experiments.ipc.unsat import suite as unsat
from experiments.ipc.unsat.scaled import suite as scaled

# The benchmark collections. A track says which of their problems it runs; it
# does not own the PDDL, so that two tracks over one collection cannot drift
# onto different revisions of it.
EXPERIMENTS = Path(__file__).parent
BENCHMARKS = EXPERIMENTS / "benchmarks"


@dataclass(frozen=True)
class Track:
    # What the track asks of each problem, then what it abstracts to answer it, such as sat/symmetries.
    name: str
    directory: Path
    suite: list[str]
    benchmarks_dir: Path
    # The modes, the first of them submitted by default.
    modes: tuple[str, ...]
    # Passed to the modes through an abstraction only; the others have no class to choose.
    abstract_arguments: tuple[str, ...] = ()
    # Passed to the modes that can find a shortest plan.
    optimizing_arguments: tuple[str, ...] = ()
    # The script that runs the modes, which plan unless they only decide solvability.
    driver: str = "scripts.planner"
    # The track whose proofs pick each mode's problems, for a track that grows them.
    base_track: str | None = None
    # Each (domain, problem) pair that copies an earlier problem of the suite, which the track never runs, to the copy
    # it keeps.
    duplicates: dict[tuple[str, str], tuple[str, str]] = field(default_factory=dict)

    @property
    def kind(self):
        return self.name.partition("/")[0]

    @property
    def source(self):
        return self.name.partition("/")[2]

    @property
    def results_file(self):
        return self.directory / "results.csv"

    @property
    def runnable_file(self):
        return self.directory / "problems.txt"

    @property
    def classes_file(self):
        return self.directory / "classes.txt"

    def class_ids(self):
        """The ID of every class each problem can collapse, as classes.txt lists them, or None without one."""
        if not self.classes_file.is_file():
            return None

        ids = defaultdict(list)
        for line in self.classes_file.read_text(encoding="utf-8").splitlines():
            if line.strip() and not line.startswith("#"):
                name, class_id = line.split("\t")[:2]
                domain, _, problem = name.rpartition("/")
                ids[(domain, problem)].append(class_id)

        return dict(ids)

    def runnable(self):
        """The (domain, problem) pairs worth submitting, or None without a runnable file.

        They are the pairs the runnable file lists, less the suite's duplicates.
        """
        # The scaled track runs every problem generate.py wrote.
        if not self.runnable_file.is_file():
            return None

        problems = set()
        for line in self.runnable_file.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if line and not line.startswith("#"):
                domain, _, problem = line.rpartition("/")
                problems.add((domain, problem))

        return frozenset(problems - self.duplicates.keys())


# Keyed by the question a track asks, then, for sat, by what it abstracts to answer it.
TRACKS = {
    track.name: track
    for track in (
        Track(
            name="sat/symmetries",
            directory=EXPERIMENTS / "ipc" / "sat" / "symmetries",
            suite=sat.SUITE,
            duplicates=sat.DUPLICATES,
            benchmarks_dir=BENCHMARKS / "downward-benchmarks",
            modes=("abs-asp", "abs-lama", "asp", "lama", "lama-symmetry-pruning", "abs-lama-symmetry-pruning", "rnd-g"),
        ),
        # The same suite, restricted to the problems numeric-fast-downward finds a
        # resource for, and planned from that resource's objects.
        Track(
            name="sat/resources",
            directory=EXPERIMENTS / "ipc" / "sat" / "resources",
            suite=sat.SUITE,
            duplicates=sat.DUPLICATES,
            benchmarks_dir=BENCHMARKS / "downward-benchmarks",
            modes=("abs-asp", "abs-lama", "asp", "lama", "lama-symmetry-pruning", "abs-lama-symmetry-pruning", "rnd-g"),
            abstract_arguments=("--abstraction-source", "resources"),
        ),
        # The hard-to-ground benchmarks, refined with gaps like sat/symmetries.
        Track(
            name="sat-htg/symmetries",
            directory=EXPERIMENTS / "htg" / "sat",
            suite=htg.SUITE,
            duplicates=htg.DUPLICATES,
            benchmarks_dir=BENCHMARKS / "htg-domains",
            modes=(
                "abs-asp",
                "abs-lama",
                "asp",
                "lama",
                "abs-powerlifted",
                "powerlifted",
                "abs-lisat",
                "lisat",
                "lama-symmetry-pruning",
                "abs-lama-symmetry-pruning",
                "rnd-g",
            ),
        ),
        # The hard-to-ground benchmarks, refined without gaps like opt/symmetries.
        Track(
            name="opt-htg/symmetries",
            directory=EXPERIMENTS / "htg" / "opt",
            suite=htg_opt.SUITE,
            duplicates=htg_opt.DUPLICATES,
            benchmarks_dir=BENCHMARKS / "htg-domains",
            modes=(
                "abs-asp",
                "abs-lmcut",
                "asp",
                "lmcut",
                "abs-powerlifted",
                "powerlifted",
                "abs-lisat",
                "lisat",
                "lmcut-symmetry-pruning",
                "abs-lmcut-symmetry-pruning",
                "rnd-g",
            ),
            optimizing_arguments=("--optimize",),
        ),
        # The optimal suite, refined without gaps so that every plan is optimal, with
        # abs-lmcut searching the abstract task optimally like its lmcut baseline.
        Track(
            name="opt/symmetries",
            directory=EXPERIMENTS / "ipc" / "opt" / "symmetries",
            suite=opt.SUITE,
            duplicates=opt.DUPLICATES,
            benchmarks_dir=BENCHMARKS / "downward-benchmarks",
            modes=(
                "abs-asp",
                "abs-lmcut",
                "asp",
                "lmcut",
                "lmcut-symmetry-pruning",
                "abs-lmcut-symmetry-pruning",
                "rnd-g",
            ),
            optimizing_arguments=("--optimize",),
        ),
        Track(
            name="opt/resources",
            directory=EXPERIMENTS / "ipc" / "opt" / "resources",
            suite=opt.SUITE,
            duplicates=opt.DUPLICATES,
            benchmarks_dir=BENCHMARKS / "downward-benchmarks",
            modes=(
                "abs-asp",
                "abs-lmcut",
                "asp",
                "lmcut",
                "lmcut-symmetry-pruning",
                "abs-lmcut-symmetry-pruning",
                "rnd-g",
            ),
            abstract_arguments=("--abstraction-source", "resources"),
            optimizing_arguments=("--optimize",),
        ),
        # The unsolvable problems of unsolve-ipc-2016, each run once at its own size to
        # find the ones each mode proves unsolvable, which the scaled tracks grow for it.
        Track(
            name="unsat/symmetries",
            directory=EXPERIMENTS / "ipc" / "unsat" / "symmetries",
            suite=unsat.SUITE,
            duplicates=unsat.DUPLICATES,
            benchmarks_dir=BENCHMARKS / "unsolve-ipc-2016",
            modes=("abs-ms", "ms", "abs-blind", "blind", "blind-symmetry-pruning"),
            driver="scripts.unsolvability",
        ),
        # Those problems with their largest class grown, to see how each mode scales on the ones it proves.
        Track(
            name="scaled/symmetries",
            directory=EXPERIMENTS / "ipc" / "unsat" / "scaled",
            suite=scaled.suite(),
            benchmarks_dir=scaled.BENCHMARKS_DIR,
            modes=("abs-ms", "ms"),
            driver="scripts.unsolvability",
            base_track="unsat/symmetries",
        ),
        # The same for the blind modes.
        Track(
            name="scaled-blind/symmetries",
            directory=EXPERIMENTS / "ipc" / "unsat" / "scaled-blind",
            suite=scaled.suite(scaled.BLIND_BENCHMARKS_DIR),
            benchmarks_dir=scaled.BLIND_BENCHMARKS_DIR,
            modes=("abs-blind", "blind", "blind-symmetry-pruning"),
            driver="scripts.unsolvability",
            base_track="unsat/symmetries",
        ),
    )
}
DEFAULT_TRACK = "sat/symmetries"


def is_domain_file(name):
    """Tell a domain file from a problem file by name.

    downward-benchmarks spells it out in full; unsolve-ipc-2016 shortens it to
    domNN, satdomNN and unknowndomNN, against probNN, satprobNN and unknownprobNN.
    """
    return "domain" in name or re.match(r"(sat|unknown)?dom\d", name) is not None


def has_other_status(name):
    """Tell the problems standing around an unsolvable one in unsolve-ipc-2016, which only probNN is."""
    return name.startswith(("satprob", "unknownprob"))
