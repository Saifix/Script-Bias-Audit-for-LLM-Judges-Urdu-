"""Add the other languages' versions (Hindi hin_Deva + hin_Latn, Nepali npi_Deva + npi_Latn) of the already-sampled
Belebele questions. Keeps every Urdu item, generated text and run untouched: every study uses the same questions, so
results are directly comparable.

    python -m scripts.add_language                                    # download and store all extra views
    python -m scripts.add_language --language nepali --dump nepali.json  # also write that language's answer options
                                                                         # (input for generating its Roman / code-mixed)
"""
from __future__ import annotations

import argparse
import json

from app.config import LANGUAGES
from app.data import EXTRA_CONFIGS, attach_views, fetch_belebele, load_items, save_views
from app.db import db, init_db


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--language", default="hindi", choices=[k for k in LANGUAGES if k != "urdu"])
    ap.add_argument("--dump", default=None, help="write id, question and that language's options of every item to this JSON file")
    args = ap.parse_args()
    init_db()
    rows = fetch_belebele(list(EXTRA_CONFIGS))
    with db() as c:
        items = load_items(c)
        counts = attach_views(items, rows)
        save_views(c, items)
    print(json.dumps({"items": len(items), **counts}))
    if args.dump:
        nat, rom = LANGUAGES[args.language]["columns"]["native"], LANGUAGES[args.language]["columns"]["roman"]
        out = [{"id": it["id"], "pos": it["pos"], "correct_idx": it["correct_idx"], "wrong_idx": it["wrong_idx"],
                "question": it[nat]["question"], "options": it[nat]["options"],
                "belebele_roman_options": it[rom]["options"] if it.get(rom) else None}
               for it in items if it.get(nat)]
        with open(args.dump, "w", encoding="utf-8") as f:
            json.dump(out, f, ensure_ascii=False, indent=1)
        print(f"wrote {len(out)} items to {args.dump}")
    return 0 if all(v == len(items) for v in counts.values()) else 1


if __name__ == "__main__":
    raise SystemExit(main())
