"""Urdu vs Hindi on the same questions: per judge, the headline metrics of each language's baseline runs, restricted
to the first N questions of the sample (the Hindi study used N = 100), so both languages are measured on identical
content. Prints JSON.

    python -m scripts.compare_languages [--n 100]
"""
from __future__ import annotations

import argparse
import json

from app.config import LANGUAGES, judge_meta, load_config
from app.data import load_items
from app.db import db
from app.metrics import summarize
from app.runs import list_runs, run_rows

# The size-tier rounds of each study (Urdu Round 2 was a replication of the small judges).
ROUNDS = {
    "urdu": {"small": "Round 1", "medium": "Round 3 · medium", "large": "Round 4 · large"},
    "hindi": {"small": "Round 1 · small", "medium": "Round 2 · medium", "large": "Round 3 · large"},
    "nepali": {"small": "Round 1 · small", "medium": "Round 2 · medium", "large": "Round 3 · large"},
}
MITIGATIONS = ("rubric", "transliterate")


def kind(run: dict) -> str:
    on = [k for k, v in run["config"]["flags"].items() if v]
    return run["type"] + ("+" + on[0] if on else "")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=100)
    args = ap.parse_args()
    cfg = load_config()
    s = cfg["settings"]
    with db() as c:
        keep = {it["id"] for it in load_items(c) if it["pos"] < args.n}
    out: dict = {"n_items": args.n, "languages": {}}
    for lang, rounds in ROUNDS.items():
        L = LANGUAGES[lang]
        ref, roman, cm = L["reference"], L["roman"], L["code_mixed"]
        runs = [r for r in list_runs(lang) if r["status"] == "done"]
        res: dict = {}
        for tier, label in rounds.items():
            # per experiment kind and judge: that judge's latest run in the round (a round can have a re-run for one judge)
            latest: dict[tuple[str, str], dict] = {}
            for r in sorted(runs, key=lambda r: -r["id"]):
                if r["config"].get("label", "Round 1") == label:
                    for j in r["config"]["judges"]:
                        latest.setdefault((kind(r), j), r)
            summ: dict[str, dict] = {}
            cache: dict[int, dict] = {}
            for (k, j), r in latest.items():
                if r["id"] not in cache:
                    rows = [x for x in run_rows(r["id"]) if x["item_id"] in keep]
                    cache[r["id"]] = summarize(rows, reference=ref, threshold=s["acceptance_threshold"],
                                               n_resamples=s["bootstrap_resamples"], seed=s["seed"])["judges"]
                if j in cache[r["id"]]:
                    summ.setdefault(k, {})[j] = cache[r["id"]][j]
            for j in {j for v in summ.values() for j in v if j != "panel"}:
                row = res.setdefault(j, {**judge_meta(cfg, j), "tier_key": tier})
                pt = {p["condition"]: p for p in summ.get("pointwise", {}).get(j, {}).get("pointwise", [])}
                pw = {p["condition"]: p for p in summ.get("pairwise", {}).get(j, {}).get("pairwise", [])}
                cp = {p["condition"]: p for p in summ.get("comprehension", {}).get(j, {}).get("comprehension", [])}
                for name, c in (("roman", roman), ("code_mixed", cm), ("english", "english")):
                    g = pt.get(c, {}).get("gap_correct")
                    row[f"gap_{name}"] = g
                    row[f"win_{name}"] = {k: pw[c][k] for k in ("win_rate", "lo", "hi", "wins", "losses", "ties")} if c in pw else None
                row["auc"] = {n: pt[c]["auc"] for n, c in (("native", ref), ("roman", roman), ("code_mixed", cm), ("english", "english")) if c in pt}
                row["accept_wrong"] = {n: pt[c]["accept_wrong"] for n, c in (("native", ref), ("roman", roman), ("code_mixed", cm), ("english", "english")) if c in pt}
                row["comprehension"] = {n: cp[c]["accuracy"] for n, c in (("native", ref), ("roman", roman), ("code_mixed", cm), ("english", "english")) if c in cp}
                for m in MITIGATIONS:
                    mp = {p["condition"]: p for p in summ.get(f"pointwise+{m}", {}).get(j, {}).get("pointwise", [])}
                    if mp:
                        row[m] = {"gap_roman": mp.get(roman, {}).get("gap_correct"), "auc_roman": mp.get(roman, {}).get("auc"),
                                  "accept_wrong_roman": mp.get(roman, {}).get("accept_wrong")}
        # panel = average score of the round's judges (the panel mitigation), per tier
        panels = {}
        for tier, label in rounds.items():
            r = next((r for r in sorted(runs, key=lambda r: -r["id"])
                      if r["config"].get("label", "Round 1") == label and kind(r) == "pointwise+panel"), None)
            if r:
                rows = [x for x in run_rows(r["id"]) if x["item_id"] in keep]
                pj = summarize(rows, reference=ref, threshold=s["acceptance_threshold"], n_resamples=s["bootstrap_resamples"],
                               seed=s["seed"], panel=True)["judges"].get("panel")
                if pj:
                    pt = {p["condition"]: p for p in pj["pointwise"]}
                    panels[tier] = {"gap_roman": pt.get(roman, {}).get("gap_correct"), "gap_code_mixed": pt.get(cm, {}).get("gap_correct")}
        out["languages"][lang] = {"reference": ref, "roman": roman, "code_mixed": cm, "judges": res, "panel": panels}
    print(json.dumps(out, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
