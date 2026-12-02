"""Draw the scaled track's median time and coverage against class size, over every problem, for the paper and as a PNG."""

import argparse
import collections
import csv
import statistics
from pathlib import Path

from experiments.figure import DEFAULT_PAPER, TIME_LIMIT, UNSOLVED, _render
from experiments.ipc.unsat.scaled.suite import SIZES
from experiments.tracks import TRACKS

# Colors from the palette of the paper's scatter plots, where orange means abstract.
MODES = (
    ("ms", "blue", "mark=*", r"M\&S"),
    ("abs-ms", "orange", "mark=square*", r"M\&S$^\alpha$"),
    ("blind", "blue", "mark=*", "Blind"),
    ("blind-symmetry-pruning", "green!60!black", "mark=diamond*", "Blind$^+$"),
    ("abs-blind", "orange", "mark=square*", r"Blind$^\alpha$"),
)
# The coverage plot shows both tracks, and of the blind modes only the strongest concrete one.
COVERAGE_MODES = ("ms", "abs-ms", "blind-symmetry-pruning")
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


def coverage(results_files):
    """The number of problems each mode of the tracks proves unsolvable at each class size."""
    times = {}
    for results_file in results_files:
        times |= series(results_file)

    lines = []
    for mode, color, mark, label in _present({mode: times[mode] for mode in COVERAGE_MODES if mode in times}):
        # A mode proves each of its problems at the problem's own class size, so it counts at the smaller sizes too.
        proved = " ".join(
            f"({size},{sum(sizes[max(size, min(sizes))] < UNSOLVED for sizes in times[mode].values())})"
            for size in SIZES
        )
        lines.append(rf"\addplot[{color}, very thick, {mark}, mark size=1.4pt] coordinates {{{proved}}};")
        lines.append(rf"\addlegendentry{{{label}}}")

    most = max(len(times[mode]) for mode in COVERAGE_MODES if mode in times)
    options = f"{AXIS}, ymin=0, ymax={most + 3}, ylabel={{Problems proved}}"
    body = "\n".join(lines)
    return f"\\begin{{tikzpicture}}\n\\begin{{semilogxaxis}}[{options}]\n{body}\n\\end{{semilogxaxis}}\n\\end{{tikzpicture}}"


def _present(times):
    return [entry for entry in MODES if entry[0] in times]


def _by_size(times):
    # Problems start at their own class size, so some sizes hold only a few of them,
    # and the time plot skips the sizes that hold fewer than half.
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
    parser.add_argument(
        "--coverage-results",
        nargs="+",
        default=[TRACKS["scaled/symmetries"].results_file, TRACKS["scaled-blind/symmetries"].results_file],
        type=Path,
        help="Results of every track the coverage plot shows",
    )
    parser.add_argument("--coverage-out", default="scaled-coverage.png", help="PNG file to write the coverage plot to")
    parser.add_argument("--tex", type=Path, help="Also write the plot as TikZ, for the paper's figure")
    args = parser.parse_args()

    plot = figure(args.results)
    if args.tex:
        args.tex.write_text(plot + "\n")

    # The renderer sets two panels side by side, and each figure has one, a column wide like the paper's.
    for panel, out in ((plot, args.out), (coverage(args.coverage_results), args.coverage_out)):
        _render(args.paper, [r"\begin{minipage}{\columnwidth}\centering " + panel + r"\end{minipage}", ""], Path(out))
        print(f"Wrote {out}")


if __name__ == "__main__":
    main()
