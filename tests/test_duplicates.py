import functools
import os
import re
import unittest
from pathlib import Path

from experiments.tracks import TRACKS, has_other_status, is_domain_file
from scripts.utils.arguments import find_domain

# The parts of a PDDL file whose order carries no meaning.
UNORDERED = (":init", ":predicates", ":requirements", ":functions", "and", "or")
TYPED_LISTS = (":objects", ":constants", ":types")
NAMES = ("problem", "domain", ":domain")


def _tree(path):
    """A PDDL file as nested lists of lowercase tokens, without comments."""
    stack = [[]]
    for token in re.findall(r"[()]|[^\s()]+", re.sub(r";[^\n]*", "", Path(path).read_text().lower())):
        if token == "(":
            stack.append([])
        elif token == ")":
            node = stack.pop()
            stack[-1].append(node)
        else:
            stack[-1].append(token)
    return stack[0]


def _typed(items):
    pairs, untyped = [], []
    tokens = iter(items)
    for item in tokens:
        if item == "-":
            kind = _canonical(next(tokens))
            pairs += [f"{name} - {kind}" for name in untyped]
            untyped = []
        else:
            untyped.append(_canonical(item))
    return sorted(pairs + [f"{name} - object" for name in untyped])


def _canonical(node):
    """The task a node states as text, the same however its unordered parts are ordered and its names spelled."""
    if isinstance(node, str):
        return node
    head, rest = (node[0], node[1:]) if node else ("", [])
    if head == "define":
        sections = [child for child in rest if not (isinstance(child, list) and child and child[0] in NAMES)]
        children = ["define", *sorted(_canonical(section) for section in sections)]
    elif head in TYPED_LISTS:
        children = [head, *_typed(rest)]
    elif head in UNORDERED:
        children = [head, *sorted(_canonical(child) for child in rest)]
    elif head == ":action":
        fields = [
            f"{key} ({' '.join(_typed(value)) if key == ':parameters' else _canonical(value)})"
            for key, value in zip(rest[1::2], rest[2::2])
        ]
        children = [head, rest[0], *sorted(fields)]
    else:
        children = [_canonical(child) for child in node]
    return "(" + " ".join(children) + ")"


def _task(problem):
    return _file(problem), _file(Path(find_domain(problem)))


# Most problems of a domain share one domain file, and the two HTG tracks share their problems.
@functools.cache
def _file(path):
    return _canonical(_tree(path))


def _problems(track):
    for domain_name in track.suite:
        for problem in sorted((track.benchmarks_dir / domain_name).glob("*.pddl")):
            if not is_domain_file(problem.name) and not has_other_status(problem.name):
                yield (domain_name, problem.name), problem


class DuplicateTests(unittest.TestCase):
    def test_every_duplicate_states_the_task_of_the_problem_it_keeps(self):
        for track in TRACKS.values():
            if not track.duplicates:
                continue
            with self.subTest(track=track.name):
                if not any(track.benchmarks_dir.glob("*/*.pddl")):
                    self.skipTest(f"{track.benchmarks_dir} is empty")
                for (domain_name, problem_name), (kept_domain, kept_problem) in track.duplicates.items():
                    self.assertNotIn((kept_domain, kept_problem), track.duplicates)
                    self.assertEqual(
                        _task(track.benchmarks_dir / domain_name / problem_name),
                        _task(track.benchmarks_dir / kept_domain / kept_problem),
                        f"{domain_name}/{problem_name}",
                    )

    # Parses every problem of every suite, which takes about a minute on the HTG problems.
    @unittest.skipUnless(os.environ.get("RUN_DUPLICATE_SCAN"), "set RUN_DUPLICATE_SCAN=1 to scan every suite")
    def test_a_track_keeps_one_problem_of_each_task(self):
        for track in TRACKS.values():
            if track.base_track:
                continue
            with self.subTest(track=track.name):
                kept = {}
                for name, problem in _problems(track):
                    if name not in track.duplicates:
                        task = _task(problem)
                        self.assertNotIn(task, kept, f"{name} copies {kept.get(task)}")
                        kept[task] = name


if __name__ == "__main__":
    unittest.main()
