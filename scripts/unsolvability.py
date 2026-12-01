"""Decide one PDDL task with a complete search, directly or through its abstraction.

The abstraction over-approximates, so the modes answer different questions.
``ms``, ``blind`` and ``blind-symmetry-pruning`` settle the task: solvable or
unsolvable. ``abs-ms`` and ``abs-blind`` search the abstraction instead, where no
plan proves the concrete task unsolvable but a plan may exist only because of the
relaxation, and is reported as unknown.
"""

import argparse

from core.pipeline.solve import check_solvability
from core.planners.decider import Decider

from .utils.arguments import abstract_planning_config, abstraction_arguments, planning_config, task_arguments
from .utils.entry import run
from .utils.reporting import print_metrics, progress_callback


def main():
    return run(_argument_parser(), _compute, _report)


def _report(result):
    print_verdict(result)
    return 0


def _compute(args):
    on_update = progress_callback()

    if args.mode.startswith("abs-"):
        return check_solvability(abstract_planning_config(args), on_update)
    return Decider(planning_config(args)).check_solvability(on_update)


def print_verdict(result):
    """Print a decision result."""
    print("\n=== RESULT ===")
    print(f"Verdict: {result['verdict']}")
    print_metrics(result["metrics"])


def _argument_parser():
    shared = task_arguments()
    abstract = abstraction_arguments()

    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    modes = parser.add_subparsers(dest="mode", required=True, title="decision modes")
    concrete = {
        "ms": "Merge-and-shrink on the task itself",
        "blind": "Blind A* on the task itself",
        "blind-symmetry-pruning": "Blind A* with orbit space search on the task itself",
    }
    for mode, text in concrete.items():
        modes.add_parser(
            mode,
            parents=[shared],
            help=text,
            formatter_class=argparse.ArgumentDefaultsHelpFormatter,
        )
    abstracted = {"abs-ms": "Merge-and-shrink on its abstraction", "abs-blind": "Blind A* on its abstraction"}
    for mode, text in abstracted.items():
        modes.add_parser(
            mode,
            parents=[shared, abstract],
            help=text,
            formatter_class=argparse.ArgumentDefaultsHelpFormatter,
        )
    return parser


if __name__ == "__main__":
    raise SystemExit(main())
