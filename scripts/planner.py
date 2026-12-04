"""Solve one PDDL task concretely or through an automatically generated abstraction."""

import argparse

from core.pipeline.solve import solve
from core.planners.registry import PLANNERS

from .utils.arguments import (
    abstract_planning_config,
    abstraction_arguments,
    optimize_arguments,
    planning_config,
    task_arguments,
)
from .utils.entry import run
from .utils.reporting import print_metrics, progress_callback


def main():
    return run(_argument_parser(), _compute, _report)


def _report(result):
    print_planning_result(result)
    return 0 if result["success"] else 1


def _compute(args):
    on_update = progress_callback()

    if args.mode.startswith("abs-"):
        return solve(abstract_planning_config(args), on_update)
    return PLANNERS[args.mode](planning_config(args)).solve(on_update)


def print_planning_result(result):
    """Print a planning result."""
    print("\n=== RESULT ===")
    print(f"Plan found: {'yes' if result['plan'] is not None else 'no'}")

    length = result["metrics"]["counters"].get("plan_length")
    if result["plan"] is not None:
        print(f"Plan length: {length}")

    print_metrics(result["metrics"])

    if result["plan"] is not None:
        print(f"\nPlan ({length} actions):")
        for action in result["plan"]:
            print(f"  {action.time_step}: ({' '.join((action.name, *action.args))})")


def _argument_parser():
    shared = task_arguments()
    abstract = abstraction_arguments()
    optimize = optimize_arguments()

    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_subparsers(dest="mode", required=True, title="planning modes")
    modes.add_parser(
        "asp",
        parents=[shared, optimize],
        help="Solve the task with ASP",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    modes.add_parser(
        "lama",
        parents=[shared],
        help="Solve the task with Fast Downward's lama-first",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    modes.add_parser(
        "lama-symmetry-pruning",
        parents=[shared],
        help="Solve the task with lama-first, pruning states symmetric to one already seen",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    modes.add_parser(
        "lmcut",
        parents=[shared],
        help="Solve the task optimally with Fast Downward's A* and LM-cut",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    modes.add_parser(
        "powerlifted",
        parents=[shared, optimize],
        help="Solve the task without grounding it, with Powerlifted's alternating BFWS, or A* and h^max to optimize",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    modes.add_parser(
        "lisat",
        parents=[shared, optimize],
        help="Solve the task without grounding it, with LiSAT's SAT encoding over a portfolio of plan lengths, "
        "or every length in turn to optimize",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    modes.add_parser(
        "lmcut-symmetry-pruning",
        parents=[shared],
        help="Solve the task optimally with A* and LM-cut, pruning symmetric states by orbit space search",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    modes.add_parser(
        "rnd-g",
        parents=[shared, optimize],
        help="Search the lifted task with cpddl, guided by h^FF, or LM-cut to optimize, on a homomorphic image of it",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    modes.add_parser(
        "abs-asp",
        parents=[shared, abstract, optimize],
        help="Find an abstract plan with ASP, then refine it with ASP",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    # Neither abs-lama nor abs-lmcut takes --optimize: lama-first's abstract plan
    # need not be shortest, and abs-lmcut always refines without gaps.
    modes.add_parser(
        "abs-lama",
        parents=[shared, abstract],
        help="Find an abstract plan with Fast Downward's lama-first, then refine it with ASP",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    modes.add_parser(
        "abs-lmcut",
        parents=[shared, abstract],
        help="Find an optimal abstract plan with Fast Downward's A* and LM-cut, then refine it optimally with ASP",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    modes.add_parser(
        "abs-lama-symmetry-pruning",
        parents=[shared, abstract],
        help="Find an abstract plan with lama-first, pruning symmetric states, then refine it with ASP",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    modes.add_parser(
        "abs-lmcut-symmetry-pruning",
        parents=[shared, abstract],
        help="Find an optimal abstract plan with A* and LM-cut, pruning symmetric states, then refine it optimally",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    modes.add_parser(
        "abs-powerlifted",
        parents=[shared, abstract, optimize],
        help="Find an abstract plan with Powerlifted, without grounding the abstract task, then refine it with ASP",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    modes.add_parser(
        "abs-lisat",
        parents=[shared, abstract, optimize],
        help="Find an abstract plan with LiSAT, without grounding the abstract task, then refine it with ASP",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    return parser


if __name__ == "__main__":
    raise SystemExit(main())
