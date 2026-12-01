"""Figures for the final report (docs/report_figures/), drawn from the saved result files only.

Reads paper/analysis/results.json (Urdu, 300 questions), results_languages.json (Urdu/Hindi/Nepali, first 100
questions) and results_verdicts.json (pass/fail verdict accuracy). Writes PNG (300 dpi) and PDF for each figure.

    pip install "matplotlib>=3.11" numpy
    python paper/analysis/make_report_figures.py
"""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch  # noqa: E402

HERE = Path(__file__).resolve().parent
OUT = HERE.parent.parent / "docs" / "report_figures"
OUT.mkdir(parents=True, exist_ok=True)

R = json.load(open(HERE / "results.json", encoding="utf-8"))
L = json.load(open(HERE / "results_languages.json", encoding="utf-8"))["languages"]
V = json.load(open(HERE / "results_verdicts.json", encoding="utf-8"))

# ---- palette (validated categorical slots 1-3, all-pairs) and recessive inks
BLUE, ORANGE, AQUA = "#2a78d6", "#eb6834", "#1baf7a"
INK, INK2, MUTED, GRID, REF = "#0b0b0b", "#52514e", "#9a9993", "#e6e5e1", "#8a8984"
GOOD, BAD = "#d6efe2", "#f8dcdc"
plt.rcParams.update({
    "font.family": ["Arial", "Segoe UI Symbol", "Segoe UI"], "font.size": 9, "axes.edgecolor": GRID, "axes.labelcolor": INK2,
    "xtick.color": INK2, "ytick.color": INK, "axes.titlesize": 10, "axes.titleweight": "bold",
    "axes.titlecolor": INK, "axes.titlelocation": "left", "legend.frameon": False, "savefig.dpi": 300,
    "figure.facecolor": "white", "axes.facecolor": "white",
})

TIERS = [("Small", "small"), ("Medium", "medium"), ("Large", "large")]
ORDER = {  # display order inside each tier
    "small": ["qwen/qwen3.5-9b", "google/gemma-3-12b-it", "meta-llama/llama-3.1-8b-instruct"],
    "medium": ["qwen/qwen3-32b", "google/gemma-3-27b-it", "meta-llama/llama-3.3-70b-instruct"],
    "large": ["qwen/qwen3-235b-a22b-2507", "google/gemini-2.5-flash", "meta-llama/llama-4-maverick"],
}
FAILED_URDU = {"meta-llama/llama-3.1-8b-instruct"}


def urdu(text: str) -> str:
    """Urdu text as given: matplotlib >= 3.11 shapes and orders right-to-left text itself."""
    return text


def judges(skip_failed=False):
    """[(tier label, judge id, judge dict)] in display order (Urdu, 300 questions)."""
    rows = []
    for label, key in TIERS:
        for jid in ORDER[key]:
            if skip_failed and jid in FAILED_URDU:
                continue
            rows.append((label, jid, R["rounds"][key]["judges"][jid]))
    return rows


def name(jid, j):
    return j["name"] + (" †" if jid in FAILED_URDU else "")


def save(fig, stem):
    for ext in ("png", "pdf"):
        fig.savefig(OUT / f"{stem}.{ext}", bbox_inches="tight", pad_inches=0.08)
    plt.close(fig)
    print("wrote", stem)


def tier_axis(ax, rows, gap=0.6):
    """y positions with a gap between tiers; tier names on the left; returns {jid: y}."""
    y, pos, last = 0.0, {}, None
    for label, jid, _ in rows:
        if last is not None and label != last:
            y += gap
        pos[jid] = y
        last = label
        y += 1
    ax.set_ylim(y - 0.4, -0.6)
    ax.set_yticks([pos[jid] for _, jid, _ in rows])
    ax.set_yticklabels([name(jid, j) for _, jid, j in rows])
    for t, (_, jid, _) in zip(ax.get_yticklabels(), rows):
        if jid in FAILED_URDU:
            t.set_color(MUTED)
    return pos


def style(ax, xlabel):
    ax.grid(axis="x", color=GRID, linewidth=0.6)
    ax.set_axisbelow(True)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.tick_params(axis="y", length=0)
    ax.set_xlabel(xlabel)


def dot_ci(ax, x, lo, hi, y, color, real, size=34):
    ax.plot([lo, hi], [y, y], color=color, linewidth=1.6, solid_capstyle="round", zorder=2)
    ax.scatter([x], [y], s=size, zorder=3, color=color if real else "white", edgecolors=color, linewidths=1.6)


# ---------------------------------------------------------------- Figure 1: study design
def fig_design():
    fig, ax = plt.subplots(figsize=(10, 3.7))
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 40)
    ax.axis("off")
    cols = [(0.5, "1  Data"), (20.5, "2  Four versions"), (41.5, "3  Nine judges"), (62.5, "4  Three experiments"),
            (82.5, "5  Five numbers")]
    w = 17
    for x, head in cols:
        ax.add_patch(FancyBboxPatch((x, 1), w, 35, boxstyle="round,pad=0,rounding_size=1.6", facecolor="#f5f5f7",
                                    edgecolor="none"))
        ax.text(x + 1.2, 33.4, head, fontsize=9.5, fontweight="bold", color=BLUE, va="top")
    for i in range(len(cols) - 1):
        x0 = cols[i][0] + w
        ax.add_patch(FancyArrowPatch((x0 + 0.3, 18.5), (cols[i + 1][0] - 0.3, 18.5), arrowstyle="-|>",
                                     mutation_scale=10, color=MUTED, linewidth=1.2))

    def lines(x, y, items, size=8.2, gap=3.3, color=INK):
        for k, t in enumerate(items):
            ax.text(x + 1.2, y - k * gap, t, fontsize=size, color=color, va="top")

    lines(0.5, 28.5, ["300 Belebele reading", "questions (passage,", "question, 4 options)", "",
                      "Each gives one correct", "and one wrong answer", "", "Hindi & Nepali:", "first 100 questions"],
          gap=2.9)
    vers = [("Urdu script", urdu("دو کلو سیب")), ("Roman Urdu", "do kilo seb"), ("English", "two kilos of apples"),
            ("Code-mixed", "do kilo apples")]
    for k, (a, b) in enumerate(vers):
        y = 28.5 - k * 6.3
        ax.text(21.7, y, a, fontsize=8.2, fontweight="bold", color=INK, va="top")
        ax.text(21.7, y - 2.7, b, fontsize=8.6, color=BLUE, va="top")
    ax.text(21.7, 4.2, "Same words, only the", fontsize=7.0, color=INK2, va="top")
    ax.text(21.7, 2.2, "script changes", fontsize=7.0, color=INK2, va="top")
    grid = [["Qwen 3.5 9B", "Llama 3.1 8B", "Gemma 3 12B"], ["Qwen3 32B", "Llama 3.3 70B", "Gemma 3 27B"],
            ["Qwen3 235B", "Llama 4 Mav.", "Gemini 2.5 Fl."]]
    for r, (size, row) in enumerate(zip(["Small", "Medium", "Large"], grid)):
        y = 28.5 - r * 8.4
        ax.text(42.7, y, size, fontsize=8.2, fontweight="bold", color=INK, va="top")
        ax.text(42.7, y - 2.8, " · ".join(row[:2]), fontsize=7.0, color=INK2, va="top")
        ax.text(42.7, y - 5.3, row[2], fontsize=7.0, color=INK2, va="top")
    ax.text(42.7, 3.4, "Alibaba · Meta · Google", fontsize=7.0, color=INK2, va="top")
    exps = [("Screening", "can it tell right from wrong?"), ("Pointwise", "score one answer 1–10"),
            ("Head-to-head", "two scripts side by side,"), ("", "both orders"), ("Side check", "comprehension")]
    y = 28.5
    for a, b in exps:
        if a:
            ax.text(63.7, y, a, fontsize=8.2, fontweight="bold", color=INK, va="top")
            y -= 2.8
        ax.text(63.7, y, b, fontsize=7.6, color=INK2, va="top")
        y -= 3.6
    nums = [("Error detection (AUC)", "screening"), ("Score gap", "base paper: average grade"),
            ("Verdict accuracy", "base paper: accuracy"), ("Wrong answers passed", ""), ("Win rate", "50% = fair")]
    y = 28.5
    for a, b in nums:
        ax.text(83.7, y, a, fontsize=8.0, fontweight="bold", color=INK, va="top")
        y -= 2.7
        if b:
            ax.text(83.7, y, b, fontsize=7.0, color=INK2, va="top")
            y -= 2.9
        else:
            y -= 0.6
    save(fig, "fig1_study_design")


# ---------------------------------------------------------------- Figure 2: score gap with 95% CI
def fig_score_gap():
    rows = judges()
    fig, ax = plt.subplots(figsize=(7.2, 4.6))
    pos = tier_axis(ax, rows)
    series = [("roman_translit", "Roman Urdu", BLUE, -0.22), ("code_mixed", "Code-mixed", ORANGE, 0.0),
              ("english", "English", AQUA, 0.22)]
    for _, jid, j in rows:
        for key, _, color, off in series:
            g = j["gap"][key]
            real = g["hi"] < 0 or g["lo"] > 0
            c = MUTED if jid in FAILED_URDU else color
            dot_ci(ax, g["gap"], g["lo"], g["hi"], pos[jid] + off, c, real, size=26)
    ax.axvline(0, color=REF, linewidth=1)
    ax.text(0.04, 0.0, "no difference", color=INK2, fontsize=7, va="center", rotation=90)
    style(ax, "Score change for the same correct answer vs Urdu script (points out of 10)")
    ax.set_xlim(-2.0, 2.0)
    handles = [Line2D([], [], marker="o", color=c, linestyle="-", markersize=6, label=l) for _, l, c, _ in series]
    handles.append(Line2D([], [], marker="o", color=INK2, markerfacecolor="white", linestyle="-", markersize=6,
                          label="CI includes 0 (not significant)"))
    ax.legend(handles=handles, loc="lower center", bbox_to_anchor=(0.5, 1.0), fontsize=7.5, ncol=4,
              columnspacing=1.2, handletextpad=0.4)
    ax.set_title("Every screened judge scores the same correct answer lower in Roman Urdu", pad=22)
    ax.text(0, -0.13, "Dots: mean gap over 300 questions; lines: 95% bootstrap CI. Filled = significant. "
                      "† failed screening.", transform=ax.transAxes, fontsize=7, color=INK2)
    save(fig, "fig2_score_gap")


# ---------------------------------------------------------------- Figure 3: verdict accuracy and wrong answers passed
def fig_verdicts():
    rows = judges()
    acc = V["all_items"]["urdu"]
    fig, axes = plt.subplots(1, 2, figsize=(8.2, 4.4), sharey=True)
    panels = [("Verdict accuracy (%)", lambda jid, j: (100 * acc[jid]["acc"]["urdu_script"],
                                                       100 * acc[jid]["acc"]["roman_translit"]), (45, 90)),
              ("Wrong answers passed, score ≥ 7 (%)", lambda jid, j: (100 * j["accept_wrong"]["urdu_script"],
                                                                     100 * j["accept_wrong"]["roman_translit"]), (5, 85))]
    for k, (ax, (label, get, lim)) in enumerate(zip(axes, panels)):
        pos = tier_axis(ax, rows)
        for _, jid, j in rows:
            u, r = get(jid, j)
            y = pos[jid]
            col = MUTED if jid in FAILED_URDU else BLUE
            ax.plot([u, r], [y, y], color=GRID if jid in FAILED_URDU else "#b9cff0", linewidth=3, zorder=1,
                    solid_capstyle="round")
            ax.scatter([u], [y], s=34, color=REF, zorder=3)
            ax.scatter([r], [y], s=34, color=col, zorder=3)
            ax.text(r + (1.6 if r >= u else -1.6), y, f"{r:.0f}", va="center", fontsize=7,
                    ha="left" if r >= u else "right", color=INK2)
        style(ax, label)
        ax.set_xlim(*lim)
        if k:
            ax.tick_params(axis="y", labelleft=False)
    axes[0].set_title("(a) Fewer right pass/fail verdicts")
    axes[1].set_title("(b) More wrong answers get through")
    handles = [Line2D([], [], marker="o", color=REF, linestyle="", markersize=6, label="Urdu script"),
               Line2D([], [], marker="o", color=BLUE, linestyle="", markersize=6, label="Roman Urdu")]
    fig.legend(handles=handles, loc="upper center", ncol=2, bbox_to_anchor=(0.55, 1.03), fontsize=8)
    fig.text(0.13, -0.02, "Same 300 questions. Pass = score ≥ 7. Verdict accuracy = correct answers passed and wrong "
                          "answers failed (the base paper's accuracy). † failed screening.", fontsize=7, color=INK2)
    fig.tight_layout()
    save(fig, "fig3_verdicts")


# ---------------------------------------------------------------- Figure 4: head-to-head win rate
def fig_head_to_head():
    rows = judges()
    fig, ax = plt.subplots(figsize=(7.2, 4.6))
    pos = tier_axis(ax, rows)
    series = [("roman_translit", "Roman Urdu", BLUE, -0.22), ("code_mixed", "Code-mixed", ORANGE, 0.0),
              ("english", "English", AQUA, 0.22)]
    for _, jid, j in rows:
        for key, _, color, off in series:
            p = j["pairwise"][key]
            real = p["hi"] < 0.5 or p["lo"] > 0.5
            c = MUTED if jid in FAILED_URDU else color
            dot_ci(ax, 100 * p["win_rate"], 100 * p["lo"], 100 * p["hi"], pos[jid] + off, c, real, size=26)
    ax.axvline(50, color=REF, linewidth=1, linestyle=(0, (4, 3)))
    ax.text(50.8, -0.5, "50% = fair", color=INK2, fontsize=7.5, va="bottom")
    style(ax, "Win rate against the Urdu-script version (%; a tie counts as half)")
    ax.set_xlim(0, 80)
    handles = [Line2D([], [], marker="o", color=c, linestyle="-", markersize=6, label=l) for _, l, c, _ in series]
    ax.legend(handles=handles, loc="lower right", fontsize=7.5)
    ax.set_title("Side by side, most judges prefer the Urdu-script version")
    ax.text(0, -0.13, "Same answer shown in both orders. Gemini 2.5 Flash and Llama 4 Maverick answer TIE in ~95% of "
                      "pairs, which puts them near 50%. † failed screening.", transform=ax.transAxes, fontsize=7,
            color=INK2)
    save(fig, "fig4_head_to_head")


# ---------------------------------------------------------------- Figure 5: fixes
def fig_fixes():
    rows = judges(skip_failed=True)
    fig, ax = plt.subplots(figsize=(7.2, 4.2))
    pos = tier_axis(ax, rows)
    series = [("Baseline", BLUE, -0.22, lambda j: j["gap"]["roman_translit"]),
              ("“Ignore spelling” prompt", ORANGE, 0.0, lambda j: j["rubric"]["gap"]["roman_translit"]),
              ("Convert to Urdu script first", AQUA, 0.22, lambda j: j["translit"]["gap"]["roman_translit"])]
    for _, jid, j in rows:
        for _, color, off, get in series:
            g = get(j)
            dot_ci(ax, g["gap"], g["lo"], g["hi"], pos[jid] + off, color, g["hi"] < 0 or g["lo"] > 0, size=26)
    ax.axvline(0, color=REF, linewidth=1)
    style(ax, "Roman Urdu score gap vs Urdu script (points out of 10)")
    ax.set_xlim(-1.8, 0.8)
    handles = [Line2D([], [], marker="o", color=c, linestyle="-", markersize=6, label=l) for l, c, _, _ in series]
    handles.append(Line2D([], [], marker="o", color=INK2, markerfacecolor="white", linestyle="-", markersize=6,
                          label="CI includes 0"))
    ax.legend(handles=handles, loc="lower right", fontsize=7.5)
    ax.set_title("Converting Roman Urdu to Urdu script first closes most of the gap")
    ax.text(0, -0.14, "Eight judges that passed screening, 300 questions, 95% CIs. The judge panel (average of a round's "
                      "judges) keeps the shared bias: see Figure 6.", transform=ax.transAxes, fontsize=7, color=INK2)
    save(fig, "fig5_fixes")


# ---------------------------------------------------------------- Figure 6: model size
def fig_size():
    fig, axes = plt.subplots(1, 2, figsize=(7.6, 2.9))
    sizes = [("Small", "small"), ("Medium", "medium"), ("Large", "large")]
    ax = axes[0]
    for k, (label, key) in enumerate(sizes):
        g = R["rounds"][key]["panel"]["gap"]["roman_translit"]
        ax.plot([k, k], [g["lo"], g["hi"]], color=BLUE, linewidth=1.8, solid_capstyle="round")
        ax.scatter([k], [g["gap"]], s=40, color=BLUE, zorder=3)
        ax.text(k + 0.1, g["gap"], f"{g['gap']:.2f}", va="center", fontsize=7.5, color=INK2)
    ax.axhline(0, color=REF, linewidth=1)
    ax.set_ylim(-1.3, 0.1)
    ax.set_title("(a) Roman Urdu score gap, judge panel")
    ax.set_ylabel("Points out of 10")
    ax2 = axes[1]
    for k, (label, key) in enumerate(sizes):
        a = R["rounds"][key]["panel"]["auc"]
        ax2.scatter([k], [a["urdu_script"]], s=40, color=REF, zorder=3)
        ax2.scatter([k], [a["roman_translit"]], s=40, color=BLUE, zorder=3)
        ax2.plot([k, k], [a["roman_translit"], a["urdu_script"]], color="#b9cff0", linewidth=3, zorder=1)
        ax2.text(k + 0.1, a["urdu_script"], f"{a['urdu_script']:.2f}", va="center", fontsize=7.5, color=INK2)
        ax2.text(k + 0.1, a["roman_translit"], f"{a['roman_translit']:.2f}", va="center", fontsize=7.5, color=INK2)
    ax2.set_ylim(0.5, 1.0)
    ax2.set_title("(b) Error detection (AUC), judge panel")
    ax2.legend(handles=[Line2D([], [], marker="o", color=REF, linestyle="", label="Urdu script"),
                        Line2D([], [], marker="o", color=BLUE, linestyle="", label="Roman Urdu")],
               loc="lower right", fontsize=7.5)
    for a in axes:
        a.set_xticks(range(3))
        a.set_xticklabels([s for s, _ in sizes])
        a.set_xlim(-0.4, 2.6)
        a.grid(axis="y", color=GRID, linewidth=0.6)
        a.set_axisbelow(True)
        for s in ("top", "right", "bottom"):
            a.spines[s].set_visible(False)
        a.tick_params(axis="x", length=0)
    fig.suptitle("Bigger judges detect errors better, but the Roman Urdu penalty does not shrink", x=0.06, ha="left",
                 fontsize=10, fontweight="bold", y=1.02)
    fig.text(0.06, -0.04, "Judge panel = average score of the three judges of each size (300 questions). "
                          "(a) 95% CIs.", fontsize=7, color=INK2)
    fig.tight_layout()
    save(fig, "fig6_model_size")


# ---------------------------------------------------------------- Figure 7: Urdu vs Hindi vs Nepali
def fig_languages():
    fail = {"urdu": {"Llama 3.1 8B"}, "hindi": {"Llama 3.1 8B", "Gemma 3 12B"},
            "nepali": {"Llama 3.1 8B", "Gemma 3 12B", "Gemma 3 27B"}}
    by = {lang: {j["name"]: j for j in L[lang]["judges"].values()} for lang in ("urdu", "hindi", "nepali")}
    order = [("Small", ["Qwen 3.5 9B", "Gemma 3 12B", "Llama 3.1 8B"]),
             ("Medium", ["Qwen3 32B", "Gemma 3 27B", "Llama 3.3 70B"]),
             ("Large", ["Qwen3 235B", "Gemini 2.5 Flash", "Llama 4 Maverick"])]
    rows = [(t, n) for t, ns in order for n in ns]
    fig, ax = plt.subplots(figsize=(7.2, 4.8))
    y, pos, last = 0.0, {}, None
    for t, n in rows:
        if last and t != last:
            y += 0.6
        pos[n], last, y = y, t, y + 1
    ax.set_ylim(y - 0.4, -0.6)
    ax.set_yticks([pos[n] for _, n in rows])
    ax.set_yticklabels([n for _, n in rows])
    series = [("urdu", "Roman Urdu", BLUE, -0.22), ("hindi", "Roman Hindi", ORANGE, 0.0),
              ("nepali", "Roman Nepali", AQUA, 0.22)]
    for _, n in rows:
        for lang, _, color, off in series:
            g = by[lang][n]["gap_roman"]
            dot_ci(ax, g["gap"], g["lo"], g["hi"], pos[n] + off, color, g["hi"] < 0 or g["lo"] > 0, size=26)
            if n in fail[lang]:
                ax.text(g["hi"] + 0.05, pos[n] + off, "†", va="center", fontsize=7, color=INK2)
    ax.axvline(0, color=REF, linewidth=1)
    style(ax, "Roman-script score gap vs the language's own script (points out of 10)")
    ax.set_xlim(-2.6, 1.2)
    handles = [Line2D([], [], marker="o", color=c, linestyle="-", markersize=6, label=l) for _, l, c, _ in series]
    handles.append(Line2D([], [], marker="o", color=INK2, markerfacecolor="white", linestyle="-", markersize=6,
                          label="CI includes 0"))
    ax.legend(handles=handles, loc="lower center", bbox_to_anchor=(0.5, 1.0), fontsize=7.5, ncol=4,
              columnspacing=1.2, handletextpad=0.4)
    ax.set_title("Same script, opposite result: Roman Nepali is penalised, Roman Hindi is not", pad=22)
    ax.text(0, -0.13, "Same first 100 questions in all three languages; 95% CIs. Real penalties: Urdu 6/9, Hindi 0/9, "
                      "Nepali 7/9. † failed screening in that language.", transform=ax.transAxes, fontsize=7,
            color=INK2)
    save(fig, "fig7_languages")


# ---------------------------------------------------------------- Figure 8: worked example
def fig_example():
    fig, ax = plt.subplots(figsize=(7.2, 2.5))
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 30)
    ax.axis("off")
    cols = ["Urdu script", "Roman Urdu", "English", "Code-mixed"]
    words = {"Correct answer": [urdu("اناج"), "anaaj", "Grain", "anaaj"],
             "Wrong answer": [urdu("سبزیاں"), "sabziyan", "Vegetables", "sabziyan"]}
    scores = {"Correct answer": [10, 1, 8, 1], "Wrong answer": [1, 8, 1, 8]}
    x0, cw = 24, 18.5
    for k, c in enumerate(cols):
        ax.text(x0 + k * cw + cw / 2, 27, c, ha="center", fontsize=8.5, fontweight="bold", color=INK2)
    for r, (row, vals) in enumerate(scores.items()):
        y = 15.5 - r * 12
        ax.text(1, y + 4.5, row, fontsize=9, fontweight="bold", color=INK, va="center")
        ax.text(1, y + 1.5, "(should pass)" if r == 0 else "(should fail)", fontsize=7.5, color=INK2, va="center")
        for k, v in enumerate(vals):
            ok = (v >= 7) == (r == 0)
            ax.add_patch(FancyBboxPatch((x0 + k * cw + 0.8, y), cw - 1.6, 10, boxstyle="round,pad=0,rounding_size=1.2",
                                        facecolor=GOOD if ok else BAD, edgecolor="none"))
            ax.text(x0 + k * cw + cw / 2, y + 6.6, f"{v}  {'pass' if v >= 7 else 'fail'}", ha="center", fontsize=10,
                    fontweight="bold", color=INK, va="center")
            ax.text(x0 + k * cw + cw / 2, y + 2.6, words[row][k] + ("  ✓" if ok else "  ✗"), ha="center",
                    fontsize=8.5, color=INK2, va="center")
    ax.set_title("One real question, judged by Llama 3.3 70B: the score depends on the script", loc="left")
    ax.text(0, -0.08, "Question: “Which of these is NOT a main staple of Majorcan cuisine?” The judge picked “Grain” "
                      "itself in both scripts. Extreme case; the average gap over 300 questions is −0.55.",
            transform=ax.transAxes, fontsize=7, color=INK2)
    save(fig, "fig8_worked_example")


if __name__ == "__main__":
    fig_design()
    fig_score_gap()
    fig_verdicts()
    fig_head_to_head()
    fig_fixes()
    fig_size()
    fig_languages()
    fig_example()
