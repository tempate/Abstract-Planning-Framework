import unittest
from pathlib import Path

from experiments.tracks import TRACKS, has_other_status, is_domain_file
from scripts.utils.arguments import find_domain


def _task(problem):
    return problem.read_bytes(), Path(find_domain(problem)).read_bytes()


class DuplicateTests(unittest.TestCase):
    def test_every_duplicate_copies_a_problem_the_track_keeps(self):
        for track in TRACKS.values():
            if not track.duplicates:
                continue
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
                with self.subTest(track=track.name, problem=f"{domain_name}/{problem_name}"):
                    self.assertIn(_task(track.benchmarks_dir / domain_name / problem_name), kept)

    def test_no_track_runs_a_duplicate(self):
        for track in TRACKS.values():
            runnable = track.runnable()
            if runnable is not None:
                self.assertFalse(runnable & track.duplicates, track.name)


if __name__ == "__main__":
    unittest.main()
