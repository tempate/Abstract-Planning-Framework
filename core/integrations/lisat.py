"""LiSAT integration: Powerlifted's fork that encodes the lifted task in SAT for a bounded plan length."""

import os
import signal
import subprocess
import sys
import time

from core.integrations.paths import LISAT_SCRIPT
from core.integrations.powerlifted import read_plan
from core.utilities.outcomes import IntegrationError, tool_failure

_SUCCESS = 0
# LiSAT ends with 12 once no plan fits its length bound, which proves nothing about longer plans.
# It ends with 11 only for a goal without a positive atom, which proves nothing either.
_NO_PLAN_WITHIN_BOUND = (11, 12)
# 247 is the driver passing on its search killed by SIGKILL, which only the memory limit sends.
_OUT_OF_MEMORY = (22, 247)

# The lengths LiSAT's README recommends for a satisficing portfolio, each given an equal share of the time.
PORTFOLIO_LENGTHS = (10, 25, 50, 100, 200)
# The benchmark time limit the portfolio divides, which experiments.run enforces on the whole process.
TIME_LIMIT = 30 * 60
# Optimal mode tries every length up to this one. A larger bound adds a variable per goal and step to every formula.
OPTIMAL_MAX_LENGTH = 1000

_STARTED = time.monotonic()


def find_plan(base_dir, domain_path, problem_path, optimize):
    """Search one PDDL task, returning its plan as Powerlifted writes one."""
    if optimize:
        plan = _search(base_dir, domain_path, problem_path, ["-l", str(OPTIMAL_MAX_LENGTH), "-o"])
        lengths = (OPTIMAL_MAX_LENGTH,)
    else:
        plan = _portfolio(base_dir, domain_path, problem_path)
        lengths = PORTFOLIO_LENGTHS

    if plan is None:
        raise IntegrationError(f"LiSAT found no plan of up to {lengths[-1]} steps")

    return plan


def _portfolio(base_dir, domain_path, problem_path):
    """Try each portfolio length in turn, each until its share of the time left runs out."""
    for index, length in enumerate(PORTFOLIO_LENGTHS):
        remaining = TIME_LIMIT - (time.monotonic() - _STARTED)
        lengths_left = len(PORTFOLIO_LENGTHS) - index
        # The last length runs until the benchmark limit kills it, so the run reads as timed out.
        timeout = remaining / lengths_left if lengths_left > 1 else None

        length_dir = os.path.join(base_dir, f"length-{length}")
        plan = _search(length_dir, domain_path, problem_path, ["-l", str(length)], timeout)
        if plan is not None:
            return plan

    return None


def _search(base_dir, domain_path, problem_path, options, timeout=None):
    """Run LiSAT once, returning its plan, or None when none fits the bound or the time runs out."""
    os.makedirs(base_dir, exist_ok=True)
    # LiSAT writes sas_plan and its translation into the working directory, so the task is named absolutely.
    command = [
        sys.executable,
        LISAT_SCRIPT,
        "--domain",
        os.path.abspath(domain_path),
        "--instance",
        os.path.abspath(problem_path),
        "--search",
        "sat",
        *options,
    ]
    # The driver runs the translator and the search as its children, so a timeout kills its whole session.
    process = subprocess.Popen(
        command, cwd=base_dir, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, start_new_session=True
    )
    try:
        stdout, stderr = process.communicate(timeout=timeout)
    except subprocess.TimeoutExpired:
        _kill_process_group(process)
        return None
    except BaseException:
        _kill_process_group(process)
        raise

    if process.returncode in _NO_PLAN_WITHIN_BOUND:
        return None
    elif process.returncode != _SUCCESS:
        raise tool_failure(
            "LiSAT", subprocess.CompletedProcess(command, process.returncode, stdout, stderr), _OUT_OF_MEMORY
        )

    return read_plan(os.path.join(base_dir, "sas_plan"))


def _kill_process_group(process):
    try:
        os.killpg(process.pid, signal.SIGKILL)
    except (ProcessLookupError, PermissionError):
        process.kill()
    process.communicate()
