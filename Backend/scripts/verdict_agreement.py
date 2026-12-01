"""Verdict accuracy and pass/fail agreement per judge (read-only).

A 1-10 score becomes a verdict: pass if >= 7. For each language and judge (latest baseline pointwise run of each
round) this prints, as JSON: verdict accuracy per condition (the base paper's accuracy, Fu & Liu 2025),
Cohen's kappa and raw agreement vs the native script, and Fleiss' kappa across the four conditions.
Run inside the backend container: python scripts/verdict_agreement.py [N_FIRST_ITEMS]
"""
import json
import sys
from collections import defaultdict

sys.path.insert(0, "/app")
from app.config import LANGUAGES  # noqa: E402
from app.db import db  # noqa: E402
from app.runs import _latest_by_judge  # noqa: E402

LABELS = {"urdu": ["Round 1", "Round 3 · medium", "Round 4 · large"],
          "hindi": ["Round 1 · small", "Round 2 · medium", "Round 3 · large"],
          "nepali": ["Round 1 · small", "Round 2 · medium", "Round 3 · large"]}


def cohen(a, b):
    n = len(a)
    if not n:
        return None
    po = sum(x == y for x, y in zip(a, b)) / n
    pa, pb = sum(a) / n, sum(b) / n
    pe = pa * pb + (1 - pa) * (1 - pb)
    return None if pe == 1 else (po - pe) / (1 - pe)


def fleiss(rows):
    """rows: list of lists of 0/1 verdicts, one list per item, same number of raters."""
    N = len(rows)
    if not N:
        return None
    k = len(rows[0])
    p1 = sum(sum(r) for r in rows) / (N * k)
    pj = [1 - p1, p1]
    Pi = []
    for r in rows:
        n1 = sum(r)
        n0 = k - n1
        Pi.append((n1 * (n1 - 1) + n0 * (n0 - 1)) / (k * (k - 1)))
    Pbar = sum(Pi) / N
    Pe = sum(p * p for p in pj)
    return None if Pe == 1 else (Pbar - Pe) / (1 - Pe)


NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 10**9
out = {}
with db() as c:
    keep = {r["id"] for r in c.execute("SELECT id FROM items WHERE pos < ?", (NMAX,))}
    for lang, labels in LABELS.items():
        L = LANGUAGES[lang]
        conds = L["conditions"]
        ref = L["reference"]
        runs = {}
        for lab in labels:
            for j, rid in _latest_by_judge("pointwise", lab, lang).items():
                runs.setdefault(j, rid)
        out[lang] = {}
        for judge, rid in runs.items():
            v = defaultdict(dict)  # (item, answer) -> cond -> verdict
            for r in c.execute("SELECT item_id, answer, condition, value FROM results WHERE run_id=? AND judge=? AND kind='pointwise' AND repeat=0 AND status='ok'", (rid, judge)):
                if r["condition"] in conds and r["value"] is not None and r["item_id"] in keep:
                    v[(r["item_id"], r["answer"])][r["condition"]] = 1 if r["value"] >= 7 else 0
            res = {"run": rid, "cohen": {}, "agree": {}, "acc": {}}
            for cond in conds:
                keys = [k for k in v if cond in v[k]]
                if keys:
                    res["acc"][cond] = sum(v[k][cond] == (1 if k[1] == "correct" else 0) for k in keys) / len(keys)
                if cond == ref:
                    continue
                pk = [k for k in v if ref in v[k] and cond in v[k]]
                a = [v[k][ref] for k in pk]
                b = [v[k][cond] for k in pk]
                res["cohen"][cond] = cohen(a, b)
                res["agree"][cond] = sum(x == y for x, y in zip(a, b)) / len(pk) if pk else None
            full = [[v[k][cd] for cd in conds] for k in v if all(cd in v[k] for cd in conds)]
            nat_rom = [[v[k][ref], v[k][L["roman"]]] for k in v if ref in v[k] and L["roman"] in v[k]]
            res["fleiss_all"] = fleiss(full)
            res["fleiss_n"] = len(full)
            res["fleiss_native_roman"] = fleiss(nat_rom)
            out[lang][judge] = res
print(json.dumps(out))
