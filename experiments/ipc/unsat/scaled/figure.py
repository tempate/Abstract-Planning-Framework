"""Draw the scaled track's median time and coverage against class size, over every problem, for the paper and as a PNG."""

import argparse
import collections
import csv
import statistics
from pathlib import Path

from experiments.figure import DEFAULT_PAPER, TIME_LIMIT, UNSOLVED, _render
from experiments.tracks import TRACKS

MODES = (
    ("ms", "conc", "mark=*", r"M\&S"),
    ("abs-ms", "abst", "mark=square*", r"M\&S$^\alpha$"),
    ("blind", "conc", "mark=*", "Blind"),
    ("blind-symmetry-pruning", "ext0", "mark=diamond*", "Blind$^+$"),
    ("abs-blind", "abst", "mark=square*", r"Blind$^\alpha$"),
)
AXIS = (
    r"scale only axis, width=0.8\columnwidth, height=0.5\columnwidth, xmin=1.8, xmax=1150,"
    " xtick={2,10,100,1000}, xticklabels={2,10,100,1000}, minor tick length=0pt,"
    " xlabel={Size of $K$},"
    " axis line style={black!50}, tick style={black!50}, xtick pos=bottom, ytick pos=left,"
    r" tick label style={font=\footnotesize}, label style={font=\footnotesize},"
    r" legend style={font=\footnotesize, draw=none, fill=none, at={(0.5,1.03)}, anchor=south,"
    " /tikz/every even column/.append style={column sep=10pt}}, legend columns=3, legend cell align=left"
)


def series(results_file):
    """Per mode, each base problem's time at each class size, with a failure at UNSOLVED."""
    times = collections.defaultdict(lambda: collections.defaultdict(dict))

    with Path(results_file).open(encoding="utf-8", newline="") as stream:
        for row in csv.DictReader(stream):
            domain, _, size = row["domain"].rpartition("/")
            proved = row["status"] == "success" and row["verdict"] == "unsolvable"
            seconds = float(row["wall_time_seconds"]) if proved else UNSOLVED
            times[row["mode"]][(domain, row["problem"])][int(size.removeprefix("size-"))] = seconds

    return times


def figure(results_file):
    times = series(results_file)

    lines = [
        rf"\addplot[black!35, dashed, no marks, forget plot] coordinates {{(1.8,{TIME_LIMIT}) (1150,{TIME_LIMIT})}};",
        rf"\node[font=\scriptsize, text=black!50, anchor=south east] at (axis cs:1150,{TIME_LIMIT}) {{time limit}};",
    ]

    for mode, color, mark, label in _present(times):
        median = " ".join(f"({size},{statistics.median(v):.2f})" for size, v in _by_size(times[mode]))

        lines.append(rf"\addplot[{color}, very thick, {mark}, mark size=1.4pt] coordinates {{{median}}};")
        lines.append(rf"\addlegendentry{{{label}}}")

    options = (
        f"{AXIS}, ymin=1, ymax=9000, ylabel={{Time (s)}},"
        f" ytick={{1,10,100,1000,{UNSOLVED:.0f}}}, yticklabels={{1,10,100,1000,fail}}"
    )

    body = "\n".join(lines)
    return (
        f"\\begin{{tikzpicture}}\n\\begin{{loglogaxis}}[{options}]\n{body}\n\\end{{loglogaxis}}\n\\end{{tikzpicture}}"
    )


def coverage(results_file):
    """The share of the problems at each class size that each mode proves unsolvable."""
    times = series(results_file)

    lines = []
    for mode, color, mark, label in _present(times):
        share = " ".join(
            f"({size},{100 * sum(seconds < UNSOLVED for seconds in v) / len(v):.1f})"
            for size, v in _by_size(times[mode])
        )
        lines.append(rf"\addplot[{color}, very thick, {mark}, mark size=1.4pt] coordinates {{{share}}};")
        lines.append(rf"\addlegendentry{{{label}}}")

    options = f"{AXIS}, ymin=0, ymax=105, ytick={{0,25,50,75,100}}, ylabel={{Problems proved (\\%)}}"
    body = "\n".join(lines)
    return f"\\begin{{tikzpicture}}\n\\begin{{semilogxaxis}}[{options}]\n{body}\n\\end{{semilogxaxis}}\n\\end{{tikzpicture}}"


def _present(times):
    # A track runs either the M&S or the blind modes.
    return [entry for entry in MODES if entry[0] in times]


def _by_size(times):
    # Problems start at their own class size, so some sizes hold only a few of them,
    # and both plots skip the sizes that hold fewer than half.
    by_size = collections.defaultdict(list)
    for sizes in times.values():
        for size, seconds in sizes.items():
            by_size[size].append(seconds)

    return [(size, v) for size, v in sorted(by_size.items()) if len(v) >= len(times) / 2]


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--results", default=TRACKS["scaled/symmetries"].results_file, type=Path)
    parser.add_argument("--paper", default=DEFAULT_PAPER, help="The paper's main.tex, whose preamble the figure uses")
    parser.add_argument("--out", default="scaled.png", help="PNG file to write the time plot to")
    parser.add_argument("--coverage-out", default="scaled-coverage.png", help="PNG file to write the coverage plot to")
    parser.add_argument("--tex", type=Path, help="Also write the plot as TikZ, for the paper's figure")
    args = parser.parse_args()

    plot = figure(args.results)
    if args.tex:
        args.tex.write_text(plot + "\n")

    # The renderer sets two panels side by side, and each figure has one, a column wide like the paper's.
    for panel, out in ((plot, args.out), (coverage(args.results), args.coverage_out)):
        _render(args.paper, [r"\begin{minipage}{\columnwidth}\centering " + panel + r"\end{minipage}", ""], Path(out))
        print(f"Wrote {out}")


if __name__ == "__main__":
    main()
