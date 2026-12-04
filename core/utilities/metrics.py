"""Structured duration and counter metrics for one planning run."""

import time
from collections.abc import Callable, Iterator
from contextlib import contextmanager
from dataclasses import dataclass, field

DURATION_LABELS = {
    "total": "Total",
    "problem_reading": "Problem reading",
    "pnf_translation": "PNF translation",
    "symmetry_discovery": "Symmetry discovery",
    "resource_detection": "Resource detection",
    "abstraction": "Abstraction",
    "abstract_pddl_writing": "Abstract PDDL writing",
    "concrete_fd": "Concrete Fast Downward",
    "abstract_fd": "Abstract Fast Downward",
    "fd_search": "Fast Downward search",
    "cpddl_search": "cpddl search",
    "concrete_asp": "Concrete SAS-to-ASP",
    "concrete_solving": "Concrete plan solving",
    "abstract_asp": "Abstract SAS-to-ASP",
    "abstract_solving": "Abstract plan solving",
    "abstract_fd_search": "Abstract Fast Downward search",
    "powerlifted_search": "Powerlifted search",
    "abstract_powerlifted_search": "Abstract Powerlifted search",
    "lisat_search": "LiSAT search",
    "abstract_lisat_search": "Abstract LiSAT search",
    "partial_fd": "Partial Fast Downward",
    "partial_asp": "Partial SAS-to-ASP",
    "partial_one_shot": "Partial one-shot solving",
    "guided_concrete_solving": "Guided concrete solving",
}

COUNTER_LABELS = {
    "relaxed_deletes": "Relaxed deletes",
    "relaxed_inequalities": "Relaxed inequalities",
    "switches_off": "Switches turned off",
    "increments": "Horizon increments",
    "abstract_horizon": "Abstract horizon",
    "concrete_horizon": "Concrete horizon",
    "abstract_plan_length": "Abstract plan length",
    "plan_length": "Plan length",
    "abstract_solve_calls": "Abstract solver calls",
    "concrete_solve_calls": "Concrete solver calls",
}


@dataclass
class PlanningMetrics:
    """Collect measurements without coupling integrations to timing logic."""

    durations: dict[str, float] = field(default_factory=dict)
    counters: dict[str, int] = field(default_factory=dict)
    abstraction: dict | None = None
    _clock: Callable[[], float] = field(default=time.perf_counter, repr=False)
    on_update: Callable[[dict, dict], None] | None = field(default=None, repr=False)

    @contextmanager
    def measure(self, name: str) -> Iterator[None]:
        """Accumulate elapsed seconds for a named phase."""
        if name not in DURATION_LABELS:
            raise ValueError(f"Unknown duration metric: {name}")

        started_at = self._clock()
        completed = False
        try:
            yield
            completed = True
        finally:
            elapsed = self._clock() - started_at
            self.durations[name] = self.durations.get(name, 0.0) + elapsed
            if completed:
                self._report({"kind": "phase_completed", "phase": name})

    def set_counter(self, name: str, value: int) -> None:
        """Set a named integer counter."""
        if name not in COUNTER_LABELS:
            raise ValueError(f"Unknown counter metric: {name}")
        self.counters[name] = value
        self._report({"kind": "counter_updated", "counter": name})

    def set_counters(self, values: dict[str, int]) -> None:
        """Set several counters, reporting them once.

        Each report rewrites the whole result file, and the search publishes its
        progress on every solver attempt.
        """
        unknown = sorted(name for name in values if name not in COUNTER_LABELS)
        if unknown:
            raise ValueError(f"Unknown counter metric: {', '.join(unknown)}")

        self.counters.update(values)
        self._report({"kind": "counters_updated", "counters": sorted(values)})

    def prefixed(self, prefix: str) -> "PrefixedMetrics":
        """These metrics under names that start with the prefix, such as abstract_."""
        return PrefixedMetrics(self, prefix)

    def set_abstraction(self, objects, object_type: str) -> None:
        """Record the collapsed object class."""
        self.abstraction = {"objects": sorted(objects), "object_type": object_type}
        self._report({"kind": "abstraction_selected"})

    def as_dict(self) -> dict:
        """Return a JSON-serializable snapshot in a stable order."""
        durations = {name: self.durations[name] for name in DURATION_LABELS if name in self.durations}
        counters = {name: self.counters[name] for name in COUNTER_LABELS if name in self.counters}
        snapshot = {"durations": durations, "counters": counters}
        if self.abstraction is not None:
            snapshot["abstraction"] = self.abstraction

        return snapshot

    def _report(self, event: dict) -> None:
        if self.on_update is not None:
            self.on_update(event, self.as_dict())


@dataclass(frozen=True)
class PrefixedMetrics:
    """A planner's metrics as its caller names them, so one run can hold two searches apart."""

    metrics: PlanningMetrics
    prefix: str

    def measure(self, name: str):
        return self.metrics.measure(self.prefix + name)

    def set_counter(self, name: str, value: int) -> None:
        self.metrics.set_counter(self.prefix + name, value)

    def set_counters(self, values: dict[str, int]) -> None:
        self.metrics.set_counters({self.prefix + name: value for name, value in values.items()})
