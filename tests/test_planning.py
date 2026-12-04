import subprocess
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

from core.pipeline.abstraction.abstract_task import build_abstract_task
from core.integrations import cpddl
from core.integrations.fast_downward import LAMA
from core.integrations.unified_planning import read_problem
from core.utilities.outcomes import OutOfMemoryError, UnsolvableTaskError
from core.pipeline.abstraction.abstract_task import write_abstract_problem
from core.utilities.metrics import PlanningMetrics
from core.planners import fd
from core.planners.asp import Asp
from core.pipeline.solve import solve
from core.planners.homomorphism import Homomorphism
from core.planners.lisat import Lisat
from core.planners.powerlifted import Powerlifted
from core.utilities.config import AbstractPlanningConfig, PlanningConfig
from core.utilities.plan import one_action_per_step


class BaselinePlanningOrchestrationTests(unittest.TestCase):
    @patch("core.planners.fd.find_pddl_plan")
    def test_the_plan_length_is_reported_rather_than_counted_from_the_output(self, find_pddl_plan):
        find_pddl_plan.return_value = ["(walk a b)", "(drive b c)"]
        config = PlanningConfig("domain.pddl", "problem.pddl")

        result = fd.FastDownward(LAMA, config).solve()

        self.assertTrue(result["success"])
        # The plan carries no occurs/2 atoms for the collector to count.
        self.assertEqual(result["metrics"]["counters"]["plan_length"], 2)

    @patch("core.planners.fd.find_sas_plan", return_value=None)
    def test_an_abstract_task_without_a_plan_proves_the_concrete_one_unsolvable(self, _find_sas_plan):
        collapsed_set = SimpleNamespace(collapsed_set=None)
        with (
            patch("core.pipeline.solve._abstract", return_value=(collapsed_set, "domain.pddl", "problem.pddl", {})),
            patch("core.pipeline.solve.pddl_to_sas", return_value="abstract.sas"),
            self.assertRaises(UnsolvableTaskError),
        ):
            solve(AbstractPlanningConfig("domain.pddl", "problem.pddl", planner="lama"))

    def test_a_powerlifted_plan_reads_as_the_actions_it_lists(self):
        with tempfile.TemporaryDirectory() as directory:
            plan_file = Path(directory, "powerlifted.plan")
            plan_file.write_text(
                "1: (pick ball1 rooma left ) ;[created objects: ]\n"
                "2: (move rooma roomb ) ;[created objects: ]\n"
                "; cost = 2 (unit cost)\n"
            )

            def search(command, **_kwargs):
                Path(command[command.index("--plan-file") + 1]).write_text(plan_file.read_text())
                return subprocess.CompletedProcess(command, 0, "", "")

            with patch("core.integrations.powerlifted.subprocess.run", side_effect=search):
                result = Powerlifted(PlanningConfig("domain.pddl", "problem.pddl")).solve()

        self.assertEqual(
            [(action.name, action.args) for action in result["plan"]],
            [("pick", ("ball1", "rooma", "left")), ("move", ("rooma", "roomb"))],
        )

    def test_lisat_tries_longer_plans_when_none_fits_a_length(self):
        # Only lengths of 25 or more fit the plan, so the portfolio must move past 10.
        def search(command, cwd, **_kwargs):
            fits = int(command[command.index("-l") + 1]) >= 25
            if fits:
                Path(cwd, "sas_plan").write_text("1: (move rooma roomb )\n")
            process = SimpleNamespace(pid=None, returncode=0 if fits else 12)
            process.communicate = lambda timeout=None: ("", "")
            return process

        with patch("core.integrations.lisat.subprocess.Popen", side_effect=search):
            result = Lisat(PlanningConfig("domain.pddl", "problem.pddl")).solve()

        self.assertEqual([(action.name, action.args) for action in result["plan"]], [("move", ("rooma", "roomb"))])

    def test_a_cpddl_plan_reads_as_the_actions_it_lists(self):
        def search(command, **_kwargs):
            # The plan file comes before the domain and the problem.
            Path(command[-3]).write_text(";; Cost: 2\n(pick ball1 rooma left)\n(move rooma roomb)\n")
            return subprocess.CompletedProcess(command, 0, "", "")

        with patch("core.integrations.cpddl.subprocess.run", side_effect=search):
            result = Homomorphism(PlanningConfig("domain.pddl", "problem.pddl")).solve()

        self.assertEqual(
            [(action.name, action.args) for action in result["plan"]],
            [("pick", ("ball1", "rooma", "left")), ("move", ("rooma", "roomb"))],
        )

    def test_cpddl_ending_without_a_plan_file_leaves_the_task_unsolved(self):
        # cpddl exits 0 on an unsolvable task and writes no plan.
        finished = lambda command, **_kwargs: subprocess.CompletedProcess(command, 0, "", "")
        with patch("core.integrations.cpddl.subprocess.run", side_effect=finished):
            result = Homomorphism(PlanningConfig("domain.pddl", "problem.pddl")).solve()

        self.assertFalse(result["success"])
        self.assertIsNone(result["plan"])

    def test_cpddl_running_out_of_memory_is_not_a_crash(self):
        # cpddl exits 255 on every error, so only its message tells memory apart.
        panicked = lambda command, **_kwargs: subprocess.CompletedProcess(
            command, 255, "Allocation of memory failed", ""
        )
        with tempfile.TemporaryDirectory() as directory:
            with (
                patch("core.integrations.cpddl.subprocess.run", side_effect=panicked),
                self.assertRaises(OutOfMemoryError),
            ):
                cpddl.find_plan(directory, "domain.pddl", "problem.pddl", cpddl.GBFS_FF)

    @patch("core.planners.fd.find_pddl_plan")
    def test_an_unsolvable_task_is_not_a_plan(self, find_pddl_plan):
        find_pddl_plan.return_value = None

        result = fd.FastDownward(LAMA, PlanningConfig("domain.pddl", "problem.pddl")).solve()

        self.assertFalse(result["success"])
        self.assertIsNone(result["plan"])


class GeneratedAbstractionTests(unittest.TestCase):
    def test_explicit_objects_create_temporary_planner_inputs(self):
        domain_text = "(define (domain d) (:types item) (:predicates (ready ?x - item)))"
        problem_text = """
(define (problem p) (:domain d)
  (:objects a b - item) (:init (ready a) (ready b)) (:goal (and)))
"""
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            domain = root / "domain.pddl"
            problem = root / "problem.pddl"
            domain.write_text(domain_text, encoding="utf-8")
            problem.write_text(problem_text, encoding="utf-8")
            config = AbstractPlanningConfig(domain, problem, objects_to_abstract=["a", "b"])

            abstract_problem = build_abstract_task(config)
            abstract_domain, abstract_problem_path, _ = write_abstract_problem(abstract_problem.problem, root / "run")
            generated = read_problem(abstract_domain, abstract_problem_path)

        self.assertEqual({item.name for item in generated.all_objects}, {abstract_problem.collapsed_set.name})


# A counter that three actions advance from 0 to 3, in the facts plasp would emit.
# plasp writes one fact per line; the encoding shows occurs/2.
COUNTER_TASK = """
variable(variable(x)).
contains(variable(x), value(x, 0)).
contains(variable(x), value(x, 1)).
contains(variable(x), value(x, 2)).
contains(variable(x), value(x, 3)).
initialState(variable(x), value(x, 0)).
goal(variable(x), value(x, 3)).
action(action(("advance", "s1"))).
action(action(("advance", "s2"))).
action(action(("advance", "s3"))).
precondition(action(("advance", "s1")), variable(x), value(x, 0)).
precondition(action(("advance", "s2")), variable(x), value(x, 1)).
precondition(action(("advance", "s3")), variable(x), value(x, 2)).
postcondition(action(("advance", "s1")), effect(unconditional), variable(x), value(x, 1)).
postcondition(action(("advance", "s2")), effect(unconditional), variable(x), value(x, 2)).
postcondition(action(("advance", "s3")), effect(unconditional), variable(x), value(x, 3)).
"""


class AspHorizonSearchTests(unittest.TestCase):
    def test_exponential_search_finds_a_plan_shorter_than_its_horizon(self):
        plasp = subprocess.CompletedProcess([], 0, stdout=COUNTER_TASK, stderr="")

        def stop_past_the_plan(_event, metrics):
            # Without empty steps no horizon past 3 holds a plan, and the search would never end.
            if metrics["counters"].get("abstract_horizon", 0) > 4:
                raise AssertionError("the search passed the first horizon holding the plan")

        with (
            patch("core.integrations.plasp.os.path.exists", return_value=True),
            patch("core.integrations.plasp.subprocess.run", return_value=plasp),
        ):
            actions = Asp(PlanningConfig("domain.pddl", "problem.pddl")).plan_sas(
                "abstract.sas", PlanningMetrics(on_update=stop_past_the_plan).prefixed("abstract_")
            )

        self.assertEqual([action.args for action in actions], [("s1",), ("s2",), ("s3",)])
        # The steps the doubling horizon left empty close up, one action per step.
        self.assertEqual([action.time_step for action in one_action_per_step(actions)], [1, 2, 3])


if __name__ == "__main__":
    unittest.main()
