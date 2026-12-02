"""Figures for the full paper (paper/full_paper/figures/), in the style of the base paper (Fu & Liu, 2025):
no titles inside the figures (the caption explains them), sized for the ACL two-column layout.

Reads only the saved result files: results.json (Urdu, 300 questions), results_languages.json (first 100 questions,
three languages) and results_verdicts.json (pass/fail accuracy and agreement).

    pip install "matplotlib>=3.11" numpy
    python paper/analysis/make_paper_figures.py
"""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402
from matplotlib.patches import FancyBboxPatch  # noqa: E402

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "full_paper" / "figures"
OUT.mkdir(parents=True, exist_ok=True)
R = json.load(open(HERE / "results.json", encoding="utf-8"))
L = json.load(open(HERE / "results_languages.json", encoding="utf-8"))["languages"]
V = json.load(open(HERE / "results_verdicts.json", encoding="utf-8"))

BLUE, ORANGE, AQUA = "#2a78d6", "#eb6834", "#1baf7a"
INK, INK2, MUTED, GRID, REF = "#0b0b0b", "#52514e", "#9a9993", "#e6e5e1", "#8a8984"
GOOD, BAD = "#1e9e6a", "#e34948"
plt.rcParams.update({
    "font.family": ["Times New Roman", "DejaVu Serif"], "font.size": 8, "axes.edgecolor": GRID,
    "axes.labelcolor": INK2, "xtick.color": INK2, "ytick.color": INK, "legend.frameon": False,
    "savefig.dpi": 300, "figure.facecolor": "white", "axes.facecolor": "white",
})
SANS = ["Arial", "Segoe UI", "Segoe UI Symbol"]

TIERS = ["small", "medium", "large"]
ORDER = {"small": ["qwen/qwen3.5-9b", "google/gemma-3-12b-it", "meta-llama/llama-3.1-8b-instruct"],
         "medium": ["qwen/qwen3-32b", "google/gemma-3-27b-it", "meta-llama/llama-3.3-70b-instruct"],
         "large": ["qwen/qwen3-235b-a22b-2507", "google/gemini-2.5-flash", "meta-llama/llama-4-maverick"]}
FAILED = {"meta-llama/llama-3.1-8b-instruct"}


def save(fig, stem):
    fig.savefig(OUT / f"{stem}.pdf", bbox_inches="tight", pad_inches=0.02)
    fig.savefig(OUT / f"{stem}.png", bbox_inches="tight", pad_inches=0.02)
    plt.close(fig)
    print("wrote", stem)


def rows():
    return [(t, j, R["rounds"][t]["judges"][j]) for t in TIERS for j in ORDER[t]]


def ypos(ax, rs, gap=0.6, names=None):
    y, pos, last = 0.0, {}, None
    for t, j, _ in rs:
        if last is not None and t != last:
            y += gap
        pos[j], last, y = y, t, y + 1
    ax.set_ylim(y - 0.4, -0.6)
    ax.set_yticks([pos[j] for _, j, _ in rs])
    ax.set_yticklabels([(names or {}).get(j, d["name"]) + (" †" if j in FAILED else "") for _, j, d in rs])
    for lab, (_, j, _) in zip(ax.get_yticklabels(), rs):
        if j in FAILED:
            lab.set_color(MUTED)
    return pos


def style(ax, xlabel):
    ax.grid(axis="x", color=GRID, linewidth=0.5)
    ax.set_axisbelow(True)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.tick_params(axis="y", length=0)
    ax.set_xlabel(xlabel)


def dot_ci(ax, x, lo, hi, y, color, real, size=16):
    ax.plot([lo, hi], [y, y], color=color, linewidth=1.2, solid_capstyle="round", zorder=2)
    ax.scatter([x], [y], s=size, zorder=3, color=color if real else "white", edgecolors=color, linewidths=1.1)


# ---------------------------------------------------------------- Figure 1: the inconsistency, one item
def fig_teaser():
    fig, ax = plt.subplots(figsize=(3.15, 2.45))
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 78)
    ax.axis("off")
    box = dict(boxstyle="round,pad=0,rounding_size=2", facecolor="white", edgecolor=MUTED, linewidth=0.8,
               linestyle=(0, (3, 2)))
    ax.add_patch(FancyBboxPatch((1, 1), 70, 76, **box))
    ax.add_patch(FancyBboxPatch((73, 1), 12.5, 76, **box))
    ax.add_patch(FancyBboxPatch((87.5, 1), 12, 76, **box))
    ax.text(3, 74, "Context:", fontsize=6.6, fontweight="bold", va="top")
    ax.text(17, 74, "Majorcan cuisine ... is based", fontsize=6.6, va="top")
    ax.text(3, 69.5, "on bread, vegetables and meat [...]", fontsize=6.6, va="top")
    ax.text(3, 64, "Q: Which of these is not a main staple?", fontsize=6.6, va="top")
    ax.plot([3, 69], [58.5, 58.5], color=GRID, linewidth=0.7)
    ax.text(79.2, 74, "LLM\nJudge", fontsize=6.6, fontweight="bold", ha="center", va="top", linespacing=0.95)
    ax.text(93.5, 74, "Human", fontsize=6.6, fontweight="bold", ha="center", va="top")
    items = [("Urdu script", "اناج", 10), ("Roman Urdu", "anaaj", 1), ("English", "Grain", 8),
             ("Code-mixed", "anaaj", 1)]
    for k, (lab, ans, score) in enumerate(items):
        y = 50 - k * 12.5
        ax.text(3, y, lab, fontsize=6.6, color=INK2, va="center")
        ax.text(24, y, "A:", fontsize=6.6, va="center")
        ax.text(29, y, ans, fontsize=7.6 if k == 0 else 6.8, va="center", color=BLUE,
                fontfamily=SANS if k == 0 else None)
        ok = score >= 7
        ax.text(79.2, y + 1.8, "✓" if ok else "✗", fontsize=10, ha="center", va="center", color=GOOD if ok else BAD,
                fontfamily=SANS)
        ax.text(79.2, y - 3.6, f"{score}/10", fontsize=5.6, ha="center", va="center", color=INK2)
        ax.text(93.5, y, "✓", fontsize=10, ha="center", va="center", color=GOOD, fontfamily=SANS)
    save(fig, "teaser")


# ---------------------------------------------------------------- Figure 3: score gap with 95% CI (two columns)
def fig_score_gap():
    rs = rows()
    fig, ax = plt.subplots(figsize=(6.3, 3.0))
    pos = ypos(ax, rs)
    series = [("roman_translit", "Roman Urdu", BLUE, -0.22), ("code_mixed", "Code-mixed", ORANGE, 0.0),
              ("english", "English", AQUA, 0.22)]
    for _, j, d in rs:
        for key, _, c, off in series:
            g = d["gap"][key]
            dot_ci(ax, g["gap"], g["lo"], g["hi"], pos[j] + off, MUTED if j in FAILED else c,
                   g["hi"] < 0 or g["lo"] > 0)
    ax.axvline(0, color=REF, linewidth=0.8)
    style(ax, "Score change for the same correct answer vs. Urdu script (points out of 10)")
    ax.set_xlim(-1.8, 1.8)
    h = [Line2D([], [], marker="o", color=c, markersize=4, label=l) for _, l, c, _ in series]
    h.append(Line2D([], [], marker="o", color=INK2, markerfacecolor="white", markersize=4, label="CI includes 0"))
    ax.legend(handles=h, loc="lower center", bbox_to_anchor=(0.5, 1.0), ncol=4, fontsize=7, handlelength=1.6)
    save(fig, "score_gap")


# ---------------------------------------------------------------- Figure 4: verdict accuracy and wrong answers passed
def fig_verdicts():
    rs = rows()
    acc = V["all_items"]["urdu"]
    fig, axes = plt.subplots(1, 2, figsize=(6.3, 2.75), sharey=True)
    getters = [(lambda j, d: (100 * acc[j]["acc"]["urdu_script"], 100 * acc[j]["acc"]["roman_translit"]),
                "(a) Verdict accuracy (%)", (45, 92)),
               (lambda j, d: (100 * d["accept_wrong"]["urdu_script"], 100 * d["accept_wrong"]["roman_translit"]),
                "(b) Wrong answers passed, score ≥ 7 (%)", (5, 85))]
    for k, (ax, (get, lab, lim)) in enumerate(zip(axes, getters)):
        pos = ypos(ax, rs)
        for _, j, d in rs:
            u, r = get(j, d)
            y = pos[j]
            ax.plot([u, r], [y, y], color=GRID if j in FAILED else "#b9cff0", linewidth=2.4, zorder=1)
            ax.scatter([u], [y], s=16, color=REF, zorder=3)
            ax.scatter([r], [y], s=16, color=MUTED if j in FAILED else BLUE, zorder=3)
        style(ax, lab)
        ax.set_xlim(*lim)
        if k:
            ax.tick_params(axis="y", labelleft=False)
    h = [Line2D([], [], marker="o", color=REF, linestyle="", markersize=4, label="Urdu script"),
         Line2D([], [], marker="o", color=BLUE, linestyle="", markersize=4, label="Roman Urdu")]
    fig.legend(handles=h, loc="upper center", ncol=2, bbox_to_anchor=(0.55, 1.04), fontsize=7)
    fig.tight_layout()
    save(fig, "verdicts")


# ---------------------------------------------------------------- Figure 5: Cohen's kappa radar (native vs each version)
def fig_radar():
    names = {"qwen/qwen3-235b-a22b-2507": "Qwen3-235B", "meta-llama/llama-4-maverick": "Llama-4-Maverick",
             "google/gemini-2.5-flash": "Gemini-2.5-Flash"}
    colors = {"qwen/qwen3-235b-a22b-2507": AQUA, "meta-llama/llama-4-maverick": ORANGE,
              "google/gemini-2.5-flash": BLUE}
    langs = [("urdu", "Urdu", ["roman_translit", "english", "code_mixed"]),
             ("hindi", "Hindi", ["roman_hindi", "english", "hindi_code_mixed"]),
             ("nepali", "Nepali", ["roman_nepali", "english", "nepali_code_mixed"])]
    axes_labels = ["Roman", "English", "Code-mixed"]
    ang = np.linspace(0, 2 * np.pi, 3, endpoint=False) + np.pi / 2
    fig, axs = plt.subplots(1, 3, figsize=(6.3, 2.2), subplot_kw={"projection": "polar"})
    for ax, (lang, title, conds) in zip(axs, langs):
        for j in names:
            vals = [V["first_100"][lang][j]["cohen"][c] for c in conds]
            a = np.concatenate([ang, ang[:1]])
            v = np.concatenate([vals, vals[:1]])
            ax.plot(a, v, color=colors[j], linewidth=1.2)
            ax.scatter(ang, vals, s=10, color=colors[j], zorder=3)
        ax.set_xticks(ang)
        ax.set_xticklabels(axes_labels, fontsize=7)
        ax.set_ylim(0, 0.85)
        ax.set_rlabel_position(150)
        ax.set_yticks([0.2, 0.4, 0.6, 0.8])
        ax.set_yticklabels(["0.2", "0.4", "0.6", "0.8"], fontsize=5.5, color=INK2)
        ax.grid(color=GRID, linewidth=0.5)
        ax.spines["polar"].set_color(GRID)
        ax.set_title(title, fontsize=8, pad=8)
    h = [Line2D([], [], marker="o", color=colors[j], markersize=4, label=n) for j, n in names.items()]
    fig.legend(handles=h, loc="lower center", ncol=3, bbox_to_anchor=(0.5, -0.06), fontsize=7)
    fig.tight_layout()
    save(fig, "radar_kappa")


# ---------------------------------------------------------------- Figure 6: model scale (grouped bars by family)
def fig_scale():
    fams = [("Qwen", ["qwen/qwen3.5-9b", "qwen/qwen3-32b", "qwen/qwen3-235b-a22b-2507"],
             ["Qwen-3.5-9B", "Qwen3-32B", "Qwen3-235B"]),
            ("Llama", ["meta-llama/llama-3.1-8b-instruct", "meta-llama/llama-3.3-70b-instruct",
                       "meta-llama/llama-4-maverick"], ["Llama-3.1-8B", "Llama-3.3-70B", "Llama-4-Mav."]),
            ("Google", ["google/gemma-3-12b-it", "google/gemma-3-27b-it", "google/gemini-2.5-flash"],
             ["Gemma-3-12B", "Gemma-3-27B", "Gemini-2.5-Fl."])]
    shades = [0.45, 0.72, 1.0]
    fig, ax = plt.subplots(figsize=(3.15, 2.05))
    w = 0.25
    for f, (fam, ids, labs) in enumerate(fams):
        for k, j in enumerate(ids):
            t = TIERS[k]
            g = R["rounds"][t]["judges"][j]["gap"]["roman_translit"]
            x = f + (k - 1) * w
            hatch = "////" if j in FAILED else None
            ax.bar(x, -g["gap"], width=w * 0.88, color=BLUE, alpha=shades[k], hatch=hatch,
                   edgecolor="white" if not hatch else BLUE, linewidth=0.4)
            ax.plot([x, x], [-g["hi"], -g["lo"]], color=INK2, linewidth=0.7)
    ax.set_xticks(range(3))
    ax.set_xticklabels([f for f, _, _ in fams])
    ax.set_ylabel("Roman Urdu penalty (points)")
    ax.set_ylim(0, 1.95)
    ax.grid(axis="y", color=GRID, linewidth=0.5)
    ax.set_axisbelow(True)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    h = [plt.Rectangle((0, 0), 1, 1, color=BLUE, alpha=a, label=l) for a, l in zip(shades, ["small", "medium", "large"])]
    ax.legend(handles=h, loc="upper left", ncol=3, fontsize=6.5, handlelength=1.2, columnspacing=0.8)
    save(fig, "model_scale")


# ---------------------------------------------------------------- Figure 7: Urdu vs Hindi vs Nepali
def fig_languages():
    fail = {"urdu": {"Llama 3.1 8B"}, "hindi": {"Llama 3.1 8B", "Gemma 3 12B"},
            "nepali": {"Llama 3.1 8B", "Gemma 3 12B", "Gemma 3 27B"}}
    by = {lang: {j["name"]: j for j in L[lang]["judges"].values()} for lang in ("urdu", "hindi", "nepali")}
    order = [("s", ["Qwen 3.5 9B", "Gemma 3 12B", "Llama 3.1 8B"]), ("m", ["Qwen3 32B", "Gemma 3 27B", "Llama 3.3 70B"]),
             ("l", ["Qwen3 235B", "Gemini 2.5 Flash", "Llama 4 Maverick"])]
    rs = [(t, n) for t, ns in order for n in ns]
    fig, ax = plt.subplots(figsize=(3.15, 3.3))
    y, pos, last = 0.0, {}, None
    for t, n in rs:
        if last and t != last:
            y += 0.6
        pos[n], last, y = y, t, y + 1
    ax.set_ylim(y - 0.4, -0.6)
    ax.set_yticks([pos[n] for _, n in rs])
    ax.set_yticklabels([n for _, n in rs], fontsize=7)
    series = [("urdu", "Roman Urdu", BLUE, -0.22), ("hindi", "Roman Hindi", ORANGE, 0.0),
              ("nepali", "Roman Nepali", AQUA, 0.22)]
    for _, n in rs:
        for lang, _, c, off in series:
            g = by[lang][n]["gap_roman"]
            dot_ci(ax, g["gap"], g["lo"], g["hi"], pos[n] + off, c, g["hi"] < 0 or g["lo"] > 0, size=12)
            if n in fail[lang]:
                ax.text(g["hi"] + 0.05, pos[n] + off, "†", va="center", fontsize=6, color=INK2)
    ax.axvline(0, color=REF, linewidth=0.8)
    style(ax, "Roman-script score gap vs. own script (points)")
    ax.set_xlim(-2.6, 1.2)
    h = [Line2D([], [], marker="o", color=c, markersize=4, label=l) for _, l, c, _ in series]
    ax.legend(handles=h, loc="lower center", bbox_to_anchor=(0.4, 1.0), ncol=3, fontsize=6.5, handlelength=1.2,
              columnspacing=0.8)
    save(fig, "languages")


if __name__ == "__main__":
    fig_teaser()
    fig_score_gap()
    fig_verdicts()
    fig_radar()
    fig_scale()
    fig_languages()
