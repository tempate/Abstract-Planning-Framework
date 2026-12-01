"""Decide a concrete task with a complete search, which settles it either way."""

from dataclasses import dataclass
from functools import partial

from core.integrations.fast_downward import BLIND, BLIND_SYMMETRY_PRUNING, has_pddl_plan
from core.integrations.ms_unsat import has_plan
from core.utilities.outcomes import SOLVABLE, UNSOLVABLE
from core.utilities.config import PlanningConfig
from core.utilities.execution import planning_run

# Whether each decision mode, without its abs- prefix, finds a plan for one PDDL task.
HAS_PLAN = {
    "ms": has_plan,
    "blind": partial(has_pddl_plan, search=BLIND),
    "blind-symmetry-pruning": partial(has_pddl_plan, search=BLIND_SYMMETRY_PRUNING),
}


@dataclass(frozen=True)
class Decider:
    """A complete search deciding a concrete task."""

    config: PlanningConfig

    def check_solvability(self, on_update=None):
        """Search the concrete task, which settles it either way."""
        config = self.config

        with planning_run("concrete", on_update) as run:
            with run.metrics.measure("fd_search"):
                found = HAS_PLAN[config.planner](run.base_dir, config.domain_path, config.problem_path, "concrete")

        return run.verdict_result(config, SOLVABLE if found else UNSOLVABLE)
