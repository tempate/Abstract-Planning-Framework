"""Plan with LiSAT, Powerlifted's fork that solves the lifted task with SAT."""

from dataclasses import dataclass

from core.integrations.fast_downward import actions_from_plan_file
from core.integrations.lisat import find_plan
from core.planners.powerlifted import Powerlifted


@dataclass(frozen=True)
class Lisat(Powerlifted):
    """LiSAT planning a PDDL task, length-optimally when the config asks for a shortest plan."""

    def plan_pddl(self, base_dir, domain_path, problem_path, metrics):
        """Search a PDDL task for a plan."""
        with metrics.measure("lisat_search"):
            lines = find_plan(base_dir, domain_path, problem_path, self.config.optimize)

        return actions_from_plan_file(lines)
