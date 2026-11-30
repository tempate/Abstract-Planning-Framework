import unittest

from experiments.figure import htg_domain
from experiments.paper import update_htg_table, update_summary, update_table

TABLE = r"""\begin{table*}
\multicolumn{17}{l}{\emph{IPC Resources}} \\
nomystery & 1 & 1 & 1 & 1 & 1 & 1 & 1 & 1 & 1 & 1 & 1 & 1 & 1 & 1 & 1 & 1 \\
thoughtful & 1 & 1 & 1 & 1 & 1 & 1 & 1 & 1 & 1 & 1 & 1 & 1 & 1 & 1 & 1 & 1 \\
\bottomrule
\label{tab:ipc-domains}
\end{table*}
"""
SUMMARY = r"""\begin{table}
\begin{tabular}{lrrrrrrrr}
 & \# & \ASP & \ASPa & \textsc{FD} & \HM & \textsc{FD}\textsuperscript{$\alpha$} & \textsc{FD}$^+$ & \textsc{FD}\textsuperscript{$+\alpha$} \\
\multicolumn{9}{l}{\emph{Resources}} \\
Satisficing & 1 & 1 & 1 & 1 & 1 & 1 & 1 & 1 \\
Optimal & 1 & 1 & 1 & 1 & 1 & 1 & 1 & 1 \\
\bottomrule
\end{tabular}
\label{tab:ipc-summary}
\end{table}
"""
HTG = r"""\begin{table*}
\begin{tabular*}{\textwidth}{@{\extracolsep{\fill}}lrrrrrrrrrrrrrrrrrrr}
 & \multicolumn{10}{c}{Satisficing} & \multicolumn{9}{c}{Optimal} \\
Domain & \# & \ASP & \ASPa & \PL & \PLa & \textsc{FD} & \HM & \textsc{FD}\textsuperscript{$\alpha$} & \textsc{FD}$^+$ & \textsc{FD}\textsuperscript{$+\alpha$} & \ASP & \ASPa & \PL & \PLa & \textsc{FD} & \HM & \textsc{FD}\textsuperscript{$\alpha$} & \textsc{FD}$^+$ & \textsc{FD}\textsuperscript{$+\alpha$} \\
blocksworld & 0 & 0 & 0 & 0 & 0 & 0 & 0 & 0 & 0 & 0 & 0 & 0 & 0 & 0 & 0 & 0 & 0 & 0 & 0 \\
rovers & 0 & 0 & 0 & 0 & 0 & 0 & 0 & 0 & 0 & 0 & 0 & 0 & 0 & 0 & 0 & 0 & 0 & 0 & 0 \\
Total & 0 & 0 & 0 & 0 & 0 & 0 & 0 & 0 & 0 & 0 & 0 & 0 & 0 & 0 & 0 & 0 & 0 & 0 & 0 \\
\end{tabular*}
\label{tab:htg}
\end{table*}
"""


class PaperTableTests(unittest.TestCase):
    def test_a_domain_row_groups_each_planner_with_its_abstraction_and_rnd_g_with_fd(self):
        counts = {
            "sat": {
                "nomystery": [19, 4, 6, None, None, 12, 14, 10, 13, 11],
                "thoughtful": [20, 5, 5, None, None, 15, 5, 5, 15, 15],
            },
            "opt": {"nomystery": [19, 0, 0, None, None, 0, 0, 0, 0, 0]},
        }
        tex, changed = update_table(TABLE, "IPC Resources", counts)

        # Powerlifted, which IPC does not run, gets no column, the best of each group is bold, rnd-g competes with FD,
        # FD's pruning competes only with its own abstraction, ties bold all of them, and a group that solves nothing
        # bolds nothing.
        self.assertIn(
            r"nomystery & 19 & 4 & \textbf{6} & 12 & \textbf{14} & 10 & \textbf{13} & 11 & 19 & 0 & 0 & 0 & 0 & 0 & 0 & 0 \\",
            tex,
        )
        # A domain only one track has reads -- on the other.
        self.assertIn(
            r"thoughtful & 20 & \textbf{5} & \textbf{5} & \textbf{15} & 5 & 5 & \textbf{15} & \textbf{15} & -- & -- & -- & -- & -- & -- & -- & -- \\",
            tex,
        )
        self.assertEqual(changed, ["nomystery", "thoughtful"])

    def test_a_row_the_results_lack_or_a_domain_the_paper_lacks_stops_the_update(self):
        row = [1, 0, 0, None, None, 1, 1, 1, 1, 1]
        for sat in ({"nomystery": row}, {"nomystery": row, "thoughtful": row, "tpp": row}):
            with self.subTest(domains=sorted(sat)), self.assertRaises(SystemExit):
                update_table(TABLE, "IPC Resources", {"sat": sat, "opt": {}})

    def test_the_summary_gives_each_track_a_row_and_bolds_the_better_of_each_pair(self):
        # Each track holds the problems, then ASP and its abstraction, PL, which IPC never runs, FD, rnd-g and FD's
        # abstraction, and FD's pruning and its abstraction.
        tracks = {
            "sat": [330, 88, 92, None, None, 305, 146, 122, 302, 310],
            "opt": [363, 122, 120, None, None, 207, 153, 132, 176, 170],
        }
        tex = update_summary(SUMMARY, "tab:ipc-summary", {"Resources": tracks})

        self.assertIn(r"Satisficing & 330 & 88 & \textbf{92} & \textbf{305} & 146 & 122 & 302 & \textbf{310} \\", tex)
        self.assertIn(r"Optimal & 363 & \textbf{122} & 120 & \textbf{207} & 153 & 132 & \textbf{176} & 170 \\", tex)

    def test_a_track_the_summary_lacks_or_the_results_lack_stops_the_update(self):
        tracks = {"sat": [1] * 3 + [None] * 2 + [1] * 5, "opt": [1] * 3 + [None] * 2 + [1] * 5}
        for summary, results in (
            (SUMMARY.replace("Optimal & 1 & 1 & 1 & 1 & 1 & 1 & 1 & 1 \\\\\n", ""), tracks),
            (SUMMARY, {"sat": tracks["sat"]}),
        ):
            with self.subTest(results=sorted(results)), self.assertRaises(SystemExit):
                update_summary(summary, "tab:ipc-summary", {"Resources": results})

    def test_the_htg_table_gives_each_domain_and_the_total_one_problem_count_and_a_block_per_track(self):
        counts = {
            "sat": {
                "blocksworld": [40, 11, 19, 20, 40, 12, 30, 9, 15, 40],
                "rovers": [35, 8, 6, 35, 18, 10, 9, 2, 10, 10],
            },
            "opt": {
                "blocksworld": [40, 11, 20, 0, 40, 12, 30, 7, 20, 40],
                "rovers": [35, 4, 3, 1, 1, 3, 5, 4, 3, 3],
            },
        }
        tex = update_htg_table(HTG, counts)

        # Each planner groups with its abstraction, and ties bold all of them.
        sat = r"35 & \textbf{8} & 6 & \textbf{35} & 18 & \textbf{10} & 9 & 2 & \textbf{10} & \textbf{10}"
        opt = r"\textbf{4} & 3 & \textbf{1} & \textbf{1} & 3 & \textbf{5} & 4 & \textbf{3} & \textbf{3}"
        self.assertIn(rf"rovers & {sat} & {opt} \\", tex)
        self.assertIn(
            r"Total & 75 & 19 & \textbf{25} & 55 & \textbf{58} & 22 & \textbf{39} & 11 & 25 & \textbf{50} & 15 &", tex
        )

    def test_an_htg_domain_one_side_lacks_stops_the_update(self):
        row = [1, 0, 0, 0, 0, 0, 0, 0, 0, 0]
        both = {"sat": {"blocksworld": row, "rovers": row}, "opt": {"blocksworld": row, "rovers": row}}
        cases = {
            "the paper": (HTG.replace("rovers &", "tpp &"), both),
            "the results": (HTG, {"sat": {"blocksworld": row}, "opt": {"blocksworld": row}}),
            "one track": (HTG, {"sat": both["sat"], "opt": {"blocksworld": row}}),
            "the same problems": (HTG, {"sat": both["sat"], "opt": {"blocksworld": row, "rovers": [2, *row[1:]]}}),
        }
        for lacking, (paper, counts) in cases.items():
            with self.subTest(lacking=lacking), self.assertRaises(SystemExit):
                update_htg_table(paper, counts)

    def test_an_htg_problem_is_counted_under_the_domain_the_paper_names(self):
        names = {
            "gnad-et-al-aaai19-large-instances/agricola-large": "agricola",
            "organic-synthesis-MIT": "organic-synthesis",
            "childsnack-contents/parsize1-cham3": "childsnack",
        }
        for domain, name in names.items():
            with self.subTest(domain=domain):
                self.assertEqual(htg_domain(domain), name)


if __name__ == "__main__":
    unittest.main()
