"""Add the Hindi versions of the already-sampled Belebele questions (hin_Deva + hin_Latn). Keeps every Urdu item,
generated text and run untouched: the Hindi study uses the same questions, so results are directly comparable.

    python -m scripts.add_language                    # download from Hugging Face and store the Hindi views
    python -m scripts.add_language --dump hindi.json  # also write the Hindi answer options (input for generating
                                                      # Roman Hindi and Hinglish options)
"""
from __future__ import annotations

import argparse
import json

from app.data import EXTRA_CONFIGS, attach_views, fetch_belebele, load_items, save_views
from app.db import db, init_db


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dump", default=None, help="write id, question and Hindi options of every item to this JSON file")
    args = ap.parse_args()
    init_db()
    rows = fetch_belebele(list(EXTRA_CONFIGS))
    with db() as c:
        items = load_items(c)
        counts = attach_views(items, rows)
        save_views(c, items)
    print(json.dumps({"items": len(items), **counts}))
    if args.dump:
        out = [{"id": it["id"], "pos": it["pos"], "correct_idx": it["correct_idx"], "wrong_idx": it["wrong_idx"],
                "question": it["hin_deva"]["question"], "options": it["hin_deva"]["options"],
                "belebele_roman_options": it["hin_latn"]["options"] if it.get("hin_latn") else None}
               for it in items if it.get("hin_deva")]
        with open(args.dump, "w", encoding="utf-8") as f:
            json.dump(out, f, ensure_ascii=False, indent=1)
        print(f"wrote {len(out)} items to {args.dump}")
    return 0 if all(v == len(items) for v in counts.values()) else 1


if __name__ == "__main__":
    raise SystemExit(main())
