import re
import unittest
from pathlib import Path

from experiments.tracks import TRACKS, has_other_status, is_domain_file
from scripts.utils.arguments import find_domain


def _pddl(path):
    """The PDDL of a file as tokens, without comments, the names of the problem and domain, or case."""
    text = re.sub(r";[^\n]*", "", Path(path).read_text().lower())
    text = re.sub(r"\(\s*define\s*\(\s*(problem|domain)\s+[^()\s]+\s*\)", "", text)
    text = re.sub(r"\(\s*:domain\s+[^()\s]+\s*\)", "", text)
    return tuple(re.findall(r"[()]|[^\s()]+", text))


def _task(problem):
    return _pddl(problem), _pddl(find_domain(problem))


class DuplicateTests(unittest.TestCase):
    def test_every_duplicate_states_the_task_of_a_problem_the_track_keeps(self):
        for track in TRACKS.values():
            if not track.duplicates:
                continue
            with self.subTest(track=track.name):
                if not any(track.benchmarks_dir.glob("*/*.pddl")):
                    self.skipTest(f"{track.benchmarks_dir} is empty")

                kept = set()
                for domain_name in track.suite:
                    for problem in (track.benchmarks_dir / domain_name).glob("*.pddl"):
                        if is_domain_file(problem.name) or has_other_status(problem.name):
                            continue
                        if (domain_name, problem.name) not in track.duplicates:
                            kept.add(_task(problem))

                for domain_name, problem_name in track.duplicates:
                    self.assertIn(_task(track.benchmarks_dir / domain_name / problem_name), kept, problem_name)


if __name__ == "__main__":
    unittest.main()
