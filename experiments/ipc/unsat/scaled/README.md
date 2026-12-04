# Scaled track

Unsolvable problems whose largest symmetric class grows to 1, 2, 5, 10, 20, 50 and 100 times its original size, to see how M&S and M&Sᵅ scale with the class. Each mode runs on the problems of `unsat/symmetries` (unsolve-ipc-2016) that it proves unsolvable at their original size, so the modes cover different problems. `scaled-blind` does the same for Blind, Blind+ and Blindᵅ.

## Example

In over-nomystery `prob01`, packages `p3` and `p4` both start at `l1` and must reach `l0`, so they form a symmetric class of size 2. `over-nomystery/times-2/prob01.pddl` adds two copies of `p3` with the same start and goal:

```diff
-p0 p1 p2 p3 p4 p5 p6 p7 - package
+p0 p1 p2 p3 p3-copy1 p3-copy2 p4 p5 p6 p7 - package
-(at p3 l1)
+(at p3 l1) (at p3-copy1 l1) (at p3-copy2 l1)
-(at p3 l0)
+(at p3 l0) (at p3-copy1 l0) (at p3-copy2 l0)
```

A copied domain constant, such as a cave-diving diver, is also declared in the domain and gets a copy of every action that names it, such as `hire-diver-d0`.

Collapsing the grown class gives the same abstract task as collapsing the original one. M&Sᵅ proves that task unsolvable, so every factor stays unsolvable, and M&Sᵅ searches the same abstract task at every factor.

## Commands

`experiments/benchmarks/scaled/<domain>/times-N/` and `scaled-blind/` are generated, not tracked. Generate them in every checkout before submitting the track.

```bash
# 1. Find the classes of unsolve-ipc-2016, then run every mode on every class of each problem
python -m experiments.scan --track unsat/symmetries --submit   # then --collect
python -m experiments.submit --track unsat --classes all

# 2. Grow the problems some mode of the track proves unsolvable; submit runs each mode on its own, from experiments/ipc/unsat/symmetries/{results.csv,classes.txt}
python -m experiments.ipc.unsat.scaled.generate
python -m experiments.submit --track scaled --classes largest
python -m experiments.ipc.unsat.scaled.generate --track scaled-blind/symmetries
python -m experiments.submit --track scaled-blind --classes largest

# 3. Median time per track, and problems each mode of both tracks proves, against growth factor
python -m experiments.ipc.unsat.scaled.figure --out scaled.png --coverage-out scaled-coverage.png
python -m experiments.ipc.unsat.scaled.figure --results experiments/ipc/unsat/scaled-blind/results.csv --out scaled-blind.png
```
