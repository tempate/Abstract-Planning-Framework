"""Argument types shared by planner command-line entry points."""

import argparse
from pathlib import Path

from core.utilities.config import ABSTRACTION_SOURCES, SYMMETRIES, AbstractPlanningConfig, PlanningConfig


def positive_int(value):
    """Parse a positive integer for argparse."""
    value = int(value)
    if value < 1:
        raise argparse.ArgumentTypeError("must be positive")
    return value


def task_arguments():
    """Parent parser for the concrete PDDL task every entry point takes."""
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument("--domain", help="Concrete domain PDDL; omit to use the domain file beside the problem")
    parser.add_argument("--problem", required=True, default=argparse.SUPPRESS, help="Concrete problem PDDL")
    return parser


def abstraction_arguments():
    """Parent parser for the options that choose the collapsed object class."""
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument(
        "--objects-to-abstract", nargs="+", help="Objects to collapse; omit to take them from the abstraction source"
    )
    parser.add_argument(
        "--abstraction-source",
        choices=ABSTRACTION_SOURCES,
        default=SYMMETRIES,
        help="Where the collapsed class comes from",
    )
    parser.add_argument(
        "--class-id",
        help="Collapse the candidate class with this ID, as classes.txt lists it; omit to collapse the largest",
    )
    return parser


def optimize_arguments():
    """Parent parser for the modes that can find a shortest plan."""
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument(
        "--optimize",
        action="store_true",
        help="Find a shortest plan",
    )
    return parser


def planning_config(args):
    """The configuration the task arguments describe."""
    optimize = getattr(args, "optimize", False)
    return PlanningConfig(_domain(args), args.problem, planner=args.mode, optimize=optimize)


def abstract_planning_config(args):
    """The configuration the task and abstraction arguments describe."""
    # An optimal abstract plan is wasted on a refinement with gaps, so abs-lmcut and abs-lmcut-symmetry-pruning always optimize.
    optimize = args.mode in ("abs-lmcut", "abs-lmcut-symmetry-pruning") or getattr(args, "optimize", False)
    return AbstractPlanningConfig(
        _domain(args),
        args.problem,
        planner=args.mode.removeprefix("abs-"),
        optimize=optimize,
        objects_to_abstract=args.objects_to_abstract,
        abstraction_source=args.abstraction_source,
        class_id=args.class_id,
    )


def _domain(args):
    return args.domain if args.domain is not None else find_domain(Path(args.problem))


def find_domain(problem):
    """Find the domain file using the naming conventions of the benchmark collections."""
    candidates = [
        "domain.pddl",
        f"{problem.stem}-domain{problem.suffix}",
        f"{problem.name[:3]}-domain.pddl",
        f"domain_{problem.name}",
        f"domain-{problem.name}",
    ]

    if "prob" in problem.stem:
        # unsolve-ipc-2016 names the pair after each other: probNN.pddl with
        # domNN.pddl, and likewise satprobNN and unknownprobNN. Guarded, or a
        # problem with no prob in its name would answer as its own domain.
        candidates.append(f"{problem.stem.replace('prob', 'dom', 1)}{problem.suffix}")
        # bag-barman and bag-transport ship no satdomNN, and their satprobNN is
        # probNN with a single symbol changed, so it belongs to the same domNN.
        # Last, or diagnosis and cave-diving would take domNN over their satdomNN.
        candidates.append(f"dom{problem.stem.partition('prob')[2]}{problem.suffix}")

    for name in candidates:
        domain = problem.parent / name
        if domain.is_file():
            return domain

    raise FileNotFoundError(f"No domain file found for {problem}")
