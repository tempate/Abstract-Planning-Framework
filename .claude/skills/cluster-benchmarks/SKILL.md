---
name: cluster-benchmarks
description: Submit benchmark runs to the SLURM cluster, watch them, and pull the results back into a PR. Use when asked to run benchmarks on the cluster, submit a suite or a subset of it, check how the cluster is going, pull or collect a run's results, fill in problems a run missed, or report on a run.
---

# Cluster benchmark runs

Benchmarks run on `copperhead`, reached over plain non-interactive ssh through the
`vivaldi` jump host. Every command there needs the conda env first:

```bash
source ~/miniconda3/etc/profile.d/conda.sh && conda activate apf
```

A run belongs to a PR. The PR is a draft from the moment its run is submitted until
its results are pushed, and ready from then on (see **Closing the loop**).

## Caution first

copperhead is a shared, sensitive system, and Daniel answers for everything that
happens on it, every action Claude takes included. Be extremely careful there. Do
nothing on the cluster you have any doubt about, and ask Daniel first whenever in
doubt.

Reading the cluster needs no approval. That covers `squeue`, `sacct`, `sinfo`, reading
logs, results and manifests, and pulling a finished run with `experiments.fetch`.

Everything that changes the cluster waits for Daniel's explicit go-ahead for that
action. Ask before any of these.

- submitting jobs, smoke tests and one-task `sbatch` jobs included
- `scancel`, `scontrol` and any other change to queued or running jobs
- creating, recreating or removing checkouts, and branches in `~/apf/.bare`
- changing `~/apf/.shared`, building or installing anything, or touching files outside `~/apf`

An approval covers the action it names and nothing more. When carrying it out needs
another step, such as a smoke test, new checkouts or a different partition, name the
step and ask before starting.

copperhead is the submit node, and it is only for submitting jobs. Never run anything
heavy on it, such as tests, smoke tests, builds, compiling or archiving. Run those on a
compute node instead, as a Slurm job (`srun` or a one-task `sbatch`), which still needs
Daniel's go-ahead. The cluster wiki explains how to get an interactive shell on a compute
node. Light commands stay fine on copperhead: queue queries, git in a checkout, listing
and reading files, `experiments.submit`, and the rsync `experiments.fetch` runs.

## Checkouts

Every run has its own checkout, a worktree of the bare repo `~/apf/.bare` at
`~/apf/<branch>`. Its `lib/downward`, `lib/pddl-symmetries`, `lib/plasp/bin`,
`lib/downward-partial-grounding`, the benchmarks and every other tool the branch
vendors (`lib/powerlifted`, `lib/numeric-fast-downward`, `lib/cpddl`,
`lib/structural-symmetries`) are symlinks into `~/apf/.shared`, the only built copy.
`new-worktree.sh` links whichever of them the branch has. Nothing is built per
checkout, so a branch that moves a submodule pointer still runs the shared build.
Before submitting such a branch, compare its pointer (`git ls-tree HEAD lib/<tool>`)
with the commit `.shared/<tool>` was built from. When they differ, the shared tool
needs a rebuild first (see **Shared tools**).

```bash
ssh -o BatchMode=yes copperhead '~/apf/new-worktree.sh <branch>'
```

The script fetches, adds the worktree, links the shared tools, and checks every
artifact before it prints `ready:`. It takes two seconds.

One run per checkout. Submitting renames `runs/` aside, and jobs still writing into
it follow it to its new name while the new manifest no longer matches them. A
branch that runs on several tracks therefore needs one checkout per track. Give
each extra one a branch name of its own at the same commit:

```bash
ssh -o BatchMode=yes copperhead 'git -C ~/apf/.bare fetch -q origin \
  && git -C ~/apf/.bare branch <branch>-<track> origin/<branch> \
  && ~/apf/new-worktree.sh <branch>-<track>'
```

Plain `git worktree add` leaves the linked directories empty. Submitting refuses
and names what is missing, rather than queueing jobs that all die the same way:

| missing | how it fails |
|---|---|
| `pybind11_blissmodule.so` | every abstract job dies in symmetry discovery |
| `lib/downward/builds/release` | exit code 36, `Could not find build 'release'` |
| `lib/plasp/bin/plasp` | `plasp binary not found`, before any solving |
| `lib/powerlifted/builds/release/search/search` | submitting refuses, since setup lists it, though only the powerlifted modes run it |
| `lib/lisat/builds/release/search/search` | the same, for the lisat modes |
| `lib/numeric-fast-downward/builds/release64` | `numeric-fast-downward binary not found`, on every resources-track job |
| `lib/downward-partial-grounding` | refinement grounds the whole task, which no row records |
| `lib/structural-symmetries/builds/release` | every `lmcut-symmetry-pruning` and `lama-symmetry-pruning` job fails before its search; a build without the current `lib/structural-symmetries.patch` fails every `lama-symmetry-pruning` job with a usage error |
| `lib/cpddl/bin/pddl-tool` | submitting refuses, since setup lists it, though only `rnd-g` runs it |

Smoke-test a branch that changes the pipeline, which the checks above cannot
judge. Run each mode it touches on a problem it solves fast and expect a valid plan.
Run it as a one-task job on a compute node, never on copperhead itself, and keep its
log in the checkout so that removing the checkout removes it. `sbatch --wrap` runs under
`sh`, so call the env's Python directly:

```bash
cd ~/apf/<branch> && sbatch --partition=broadwell --time=0:15:00 --mem=8G \
  --output=smoke-%j.log --wrap "~/miniconda3/envs/apf/bin/python -m scripts.planner abs-asp \
  --domain experiments/benchmarks/downward-benchmarks/gripper/domain.pddl \
  --problem experiments/benchmarks/downward-benchmarks/gripper/prob01.pddl"
```

A checkout cannot follow a force-pushed branch, such as one rebased onto a newer
`main`. When it has no queued jobs, remove it and make it again with `new-worktree.sh`,
after asking. A plain fast-forward that moves a submodule pointer fails with
`Could not access submodule`. Merge with `git -c submodule.recurse=false merge --ff-only`,
then replace the empty directory it leaves with the symlink again.

Removing a checkout needs `--force`, since the symlinks read as local changes:

```bash
ssh -o BatchMode=yes copperhead 'git -C ~/apf/.bare worktree remove --force ~/apf/<branch>'
```

Setting up checkouts, smoke-testing and submitting can take minutes. Name each step
first, and once Daniel has approved all of them, chain them in one background command.
Never chain in a step he has not approved.

## Submitting

```bash
python -m experiments.submit --track sat --abstraction-source symmetries
```

| track | modes | baseline |
|---|---|---|
| `sat` | `asp`, `abs-asp`, `lama`, `abs-lama`, `lama-symmetry-pruning`, `rnd-g` | `lama`, Fast Downward's lama-first, `lama-symmetry-pruning`, the same pruning states symmetric to one already seen (DKS), and `rnd-g`, the lifted planner of Horčík et al. in cpddl with GBFS and h^FF |
| `opt` | `asp`, `abs-asp`, `lmcut`, `abs-lmcut`, `lmcut-symmetry-pruning`, `rnd-g` | `lmcut`, A* with LM-cut, `lmcut-symmetry-pruning`, the same with orbit space search, and `rnd-g` with A* and LM-cut on unit costs |
| `sat-htg`, `opt-htg` | the sat or opt modes, plus `powerlifted`, `abs-powerlifted`, `lisat`, `abs-lisat` | as sat or opt; Powerlifted runs alternating BFWS, or A* with h^max on opt; LiSAT runs its length portfolio, or every length on opt |

`--abstraction-source resources` collapses resources instead of symmetric objects.
`--track sat-htg` and `--track opt-htg` run the hard-to-ground benchmarks, with
results in `experiments/htg/<sat|opt>/`. Submit runs every mode of the track unless
`--modes` names some, and refuses a mode its track does not run.

`experiments.report` compares only problems every mode in the CSV finished, so a
mode left out of a run shrinks every table. Leave a mode out only when its results
from an earlier run still hold, such as the baselines under a refinement change.

Runs go to `broadwell` by default, one CPU generation, so timings compare across runs.
It has been the default since 2026-11-25, and `runs.md` counts every row that ran on
sunnycove as stale. Pass `--partition any` only to fill a queue whose timings you will not
publish. It spans two CPU generations and caps each job at one hour.

An abstract mode runs, by default, the class it did best with in the track's
`results.csv`, plus every class `classes.txt` lists for a problem without a result
or whose best class it no longer lists. `--classes all` runs every class. A class
goes by an ID made of its type, size and objects, such as `room-8-a41c9e`, in
`classes.txt`, the results and `best_classes.csv`, so a rescan never renames one.
A job detects its classes itself and fails when its ID is not among them.

To submit a subset, name it:

```bash
python -m experiments.submit --domains driverlog gripper --problems p07 p08
```

`--problems` matches by file name in every domain submitted, so the run is the cross
product of the two lists. A subset that picks different problems per domain runs
more than asked whenever names repeat across domains, as `p01` does. Keep the
intended (domain, problem) pairs and report on those alone. `--dry-run` prints the
job count without touching `runs/` or the queue, so compare it with the pairs first.

When `fetch` reports `Incomplete benchmark run: <n> expected results are missing`,
resubmit exactly those, each with the class and on the track the run used, rather
than a cross product:

```bash
python -m experiments.submit --retry-missing ~/apf/<checkout>/runs/
```

It reads the run before setting `runs/` aside. Pull the retry like any run, and
`collect` keeps the rows the first run already returned.

When the run is for an open PR, make the PR a draft in the same step:

```bash
gh pr ready <n> --undo
```

Then start a background watch (see **Watching a run**).

## The queue

Pending jobs start by priority. Fairshare and job size are equal across your own
jobs, so among them the one that has waited longest starts first. Two things bend
that order. Backfill starts a later job early when it fits a gap. A requeued task
restarts its age and falls behind. To put one run ahead of your others, lower the
others, which only touches your own jobs. It changes queued jobs, so ask first:

```bash
scontrol update job=<array job id> nice=300
```

`sacct` shows some tasks as FAILED with exit code `4:0`. Those are CopperBench
refusing to start a finished task twice, and their stdout says
`Solver already finished before`. Their results are intact.

## Watching a run

Every run in the queue gets a background watch without being asked, including runs
submitted in an earlier session. Keep one watch for all queued runs, which exits as soon
as any run drains and names it. Pull that run, then start the watch again for the rest.
Poll every hour while a run likely has three hours or more left, and every 15 minutes
after that. Open a fresh ssh for each poll, and treat a failed ssh as no answer, never as
an empty queue. When Daniel asks to stop a watch, stop it and do not restart it unasked
until new runs go in:

```bash
while true; do
  queue=$(ssh -o BatchMode=yes -o ConnectTimeout=20 copperhead 'squeue -u dquilez -h -o "%j"') \
    || { sleep 60; continue; }
  grep -qE '<run-name>|<other-run-name>' <<<"$queue" || break
  sleep 900   # 3600 while three hours or more are likely left
done
```

Start the loop as a background command, never in the foreground. A run takes hours,
and a foreground loop blocks the session for all of them, while a background one
reports back when the run drains.

The run's name is the `run-<timestamp>` directory submit wrote. For progress, count
states per run:

```bash
ssh -o BatchMode=yes copperhead 'sacct -u dquilez -S <date> -X -n -P --name=<run-name> -o State | sort | uniq -c'
```

`python -m experiments.status` reports the run's queued and running jobs and what
its results say so far. `--all` answers "how is the cluster" instead, with one line per
run of the last two days, its checkout, and its jobs by state, counting exit-4 tasks
as `skipped` rather than failed. It opens its own ssh, so run it locally from a checkout of
the branch, never on copperhead.

## Pulling a finished run

```bash
python -m experiments.fetch --remote-dir '~/apf/<checkout>/runs/'
```

`fetch` refuses while the run still has jobs queued, rsyncs it into a fresh
temporary directory, and collects it into the CSV of the track the manifest names.
It prints the producing commit and the directory, which holds the run's
`manifest.json`. That directory sits in `/tmp`, so copy the manifest somewhere lasting
while the PR still needs it. The rsync can take minutes, so pull in the background too.
`--remote-dir` defaults to the checkout named after the current branch.

`runs.md` needs the partition the run used, which the manifest does not record:

```bash
ssh -o BatchMode=yes copperhead 'sacct -u dquilez -S <date> -X -n -P -o WorkDir,Partition | grep "/<checkout>/" | cut -d"|" -f2 | sort | uniq -c'
```

`fetch` collects only into a checkout whose code matches the commit that produced
the run. Commits that touch only `results.csv`, `report.md` or `best_classes.csv` do not count. When the
branch has moved on with code changes that cannot change behavior, collect in a
detached checkout of the producing commit and copy the CSVs to the branch tip.

Collect replaces a row where the run holds its (domain, problem, mode, class). When
the run re-ran a class the CSV already holds, it also drops the other classes of that
problem and mode, since they measure older code. A run that only adds classes, as
`--skip-manifests` does with `--classes all`, leaves the earlier rows alone. A job that never reported leaves
every row alone, its own included. Problems the run did
not touch keep their rows. For the PR's numbers, keep only the
abstract rows the run's manifest lists, and compare against the base on the same
problems and classes. A problem that left the suite keeps its old row until you
delete it.

## Before reporting on a run

```bash
awk -F, '$5=="running"' experiments/ipc/<track>/<source>/results.csv experiments/htg/<track>/results.csv | wc -l
```

A `running` row is a job killed without a terminal status, not live work. Report the
run as partial rather than averaging over them. `interrupted` is runsolver's memory
limit and `out of memory` is a tool's own. Both are results. Check `status`
for `error` and `killed (signal 9)` too, since one domain can contribute nothing
while the totals look healthy. In a CSV collected before #101, a crash reads
`no plan found` and a memory kill `running`.

A task gets `--mem-per-cpu` times `--cpus-per-task`, 2731 MB × 3 = 8 GB, the same as
runsolver's limit. Slurm counts the Python wrapper too, so it can kill a fast-growing
tool before runsolver notices. That shows as an `error` whose message names exit 247
or −9, with `oom-kill` in the task's `slurm_logs/*_stderr.log`. Treat it as out of
memory, teach the integration its exit code, and relabel the rows without a rerun.

## Closing the loop

When a watch reports a run done, do all of this without being asked:

1. Pull every run of the PR into its branch.
2. Regenerate each touched track's report with `python -m experiments.report <results.csv>`.
3. Commit the CSVs and reports as `Update results`.
4. Push, and mark the PR ready with `gh pr ready <n>` in the same step.
5. Rewrite the description around the run's numbers and figures, following **Experiment PRs** in the `pull-requests` skill, and drop numbers from earlier runs.

## Cleaning up after a PR

Keep the cluster clean. When a PR merges or closes, removing what it left on the cluster
is part of finishing it, not an optional extra.

1. List everything the PR left. That means every checkout it ran from (the branch's own
   and its `<branch>-<track>` copies), their branches in `~/apf/.bare`, and any file
   created for it outside a checkout, such as smoke logs, skip lists, manifests,
   scripts and backups.
2. Check that none of those checkouts has a queued job or local changes.
3. Show Daniel the list and ask once, since removing files changes the cluster (see
   **Caution first**). For a closed PR, say that its raw runs are the only copy left.
4. Remove exactly what he approved, in the background, then list `~/apf` again to
   show nothing is left.

```bash
ssh -o BatchMode=yes copperhead 'squeue -u dquilez -h -o "%Z" | grep -c "/<branch>"; ls -A ~/apf'
ssh -o BatchMode=yes copperhead 'for b in <branch> <branch>-<track>; do
  git -C ~/apf/.bare worktree remove --force ~/apf/$b && git -C ~/apf/.bare branch -D $b; done'
```

Leave the checkouts of PRs that are still open, and `~/apf/main`.

Avoid leftovers in the first place. Keep a run's helper files, smoke logs included,
inside its checkout, so removing the checkout removes them too. A file that has to live
elsewhere, such as a backup in `~/apf/.shared`, goes on the PR's cleanup list the moment
it is created.

## Shared tools

Every checkout runs the one build in `~/apf/.shared`, so changing it changes every
queued and running job at once. Building or replacing anything there needs Daniel's
go-ahead (see **Caution first**) and runs on a compute node.

- **Rebuilding a tool jobs use.** Check `squeue` first. While any job could run it,
  build into a new directory and move it into place only once Daniel agrees, or wait until
  the queue is empty.
- **A PR that vendors a new tool**, as Powerlifted, cpddl and structural-symmetries did,
  needs its build in `.shared` and a block in `~/apf/new-worktree.sh` that links it and
  checks its binary, before its first run. Both are cluster changes, so ask first. When
  that PR closes without merging, the build and the block go on its cleanup list.

### Rebuilding numeric-fast-downward

`~/apf/.shared/numeric-fast-downward` is the vendored source at `fac7ce0` with
`lib/numeric-fast-downward.patch` applied. The patch makes it build without CPLEX,
which the cluster lacks.

COIN lives in its own prefix, `~/apf/.shared/coin`, not in the `apf` env, where
installing would disturb running jobs. `FindOSI.cmake` reads `DOWNWARD_COIN_ROOT`,
and `build.py` has a bare `python` shebang that does not resolve here. Install and
build on a compute node, never on copperhead. Nobody has checked that the compute
nodes reach conda-forge, so expect `conda create` to fail there and ask Daniel how to
proceed if it does:

```bash
srun --partition=sunnycove --cpus-per-task=4 --mem=8G --time=1:00:00 bash -c '
  source ~/miniconda3/etc/profile.d/conda.sh
  conda create -y -p ~/apf/.shared/coin -c conda-forge coin-or-osi coin-or-clp coin-or-utils
  export DOWNWARD_COIN_ROOT=~/apf/.shared/coin
  cd ~/apf/.shared/numeric-fast-downward && python3 ./build.py release64 -j4'
```

`ldd` on the binary must resolve the COIN libraries through RPATH, or the jobs need
`LD_LIBRARY_PATH` too. Detection exits through the no-solution path even on success,
so `Found <n>/<m> resource variables` on stdout is the only sign it worked.
