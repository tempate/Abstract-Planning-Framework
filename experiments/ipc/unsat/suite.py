"""The unsolvability benchmark suite, the FINAL domains of unsolve-ipc-2016.

The problems known to be unsolvable are the probNN of each domain: satprobNN is
the solvable twin beside it and unknownprobNN was never settled. Both are skipped
by name in ``experiments.submit``. Of those, ``problems.txt`` lists the
ones worth submitting, whose header carries the
command that regenerates it from a collected run.
"""

SUITE = [
    "bag-barman",
    "bag-gripper",
    "bag-transport",
    "bottleneck",
    "cave-diving",
    "chessboard-pebbling",
    "diagnosis",
    "document-transfer",
    "over-nomystery",
    "over-rovers",
    "over-tpp",
    "pegsol",
    "pegsol-row5",
    "sliding-tiles",
    "tetris",
]

# Problems that state the same task as an earlier one of SUITE, domain included, up to names, comments,
# whitespace, case and the order of atoms, objects and actions. Every track leaves them out.
# Each maps to the problem it copies, which stays.
DUPLICATES = {
    ("bag-transport", "prob25.pddl"): ("bag-transport", "prob23.pddl"),
    ("bag-transport", "prob28.pddl"): ("bag-transport", "prob26.pddl"),
    ("diagnosis", "prob19.pddl"): ("diagnosis", "prob17.pddl"),
    ("diagnosis", "prob20.pddl"): ("diagnosis", "prob18.pddl"),
    ("over-nomystery", "prob17.pddl"): ("over-nomystery", "prob12.pddl"),
    ("over-rovers", "prob02.pddl"): ("over-rovers", "prob01.pddl"),
    ("over-rovers", "prob20.pddl"): ("over-rovers", "prob19.pddl"),
    ("pegsol", "prob06.pddl"): ("pegsol", "prob05.pddl"),
    ("pegsol", "prob10.pddl"): ("pegsol", "prob09.pddl"),
    ("pegsol", "prob12.pddl"): ("pegsol", "prob11.pddl"),
    ("pegsol", "prob14.pddl"): ("pegsol", "prob13.pddl"),
    ("pegsol", "prob16.pddl"): ("pegsol", "prob15.pddl"),
    ("pegsol", "prob18.pddl"): ("pegsol", "prob17.pddl"),
    ("pegsol", "prob20.pddl"): ("pegsol", "prob19.pddl"),
    ("pegsol", "prob22.pddl"): ("pegsol", "prob21.pddl"),
    ("pegsol", "prob24.pddl"): ("pegsol", "prob23.pddl"),
    ("pegsol", "prob26.pddl"): ("pegsol", "prob25.pddl"),
    ("pegsol", "prob28.pddl"): ("pegsol", "prob27.pddl"),
    ("pegsol", "prob30.pddl"): ("pegsol", "prob29.pddl"),
}
