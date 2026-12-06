#!/usr/bin/env python3
"""Is model B really better than model A on the test set?  Paired, per-document comparison.

  python3 scripts/compare.py --gold data/test/gold.jsonl --a results/pred_base.jsonl --b results/pred_run2.jsonl

Reports:
  - micro F1 for both and the gap
  - per-document wins / losses / ties (F1 of each doc)
  - 95% paired bootstrap interval for the micro-F1 gap (resampling documents)
  - per-language gap, hallucination rate for both
Verdict "clear win" = gap CI entirely above 0, hallucination not worse, no language worse by > 0.05.
"""
import argparse
import random
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import evaluate as ev  # noqa: E402


def per_doc(gold_rows, pred_rows):
    """(tp, fp, fn, halluc, gold_nulls) per doc, keyed by id."""
    preds = {r["id"]: r.get("output") for r in pred_rows}
    out = {}
    for row in gold_rows:
        p = ev.parse_output(preds.get(row["id"]))
        fields, _, _, h, gn = ev.score_doc(row["gold"], p)
        tp = sum(v[0] for v in fields.values())
        fp = sum(v[1] for v in fields.values())
        fn = sum(v[2] for v in fields.values())
        out[row["id"]] = (tp, fp, fn, h, gn)
    return out


def micro_f1(docs, ids):
    tp = sum(docs[i][0] for i in ids)
    fp = sum(docs[i][1] for i in ids)
    fn = sum(docs[i][2] for i in ids)
    p = tp / (tp + fp) if tp + fp else 1.0
    r = tp / (tp + fn) if tp + fn else 1.0
    return 2 * p * r / (p + r) if p + r else 0.0


def halluc(docs, ids):
    h = sum(docs[i][3] for i in ids)
    n = sum(docs[i][4] for i in ids)
    return h / n if n else 0.0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--gold", required=True)
    ap.add_argument("--a", required=True, help="reference model (e.g. base)")
    ap.add_argument("--b", required=True, help="candidate model (e.g. run2)")
    ap.add_argument("--n-boot", type=int, default=10000)
    ap.add_argument("--seed", type=int, default=0)
    args = ap.parse_args()

    gold = ev.load_jsonl(args.gold)
    A = per_doc(gold, ev.load_jsonl(args.a))
    B = per_doc(gold, ev.load_jsonl(args.b))
    ids = [r["id"] for r in gold]
    na, nb = Path(args.a).stem, Path(args.b).stem

    fa, fb = micro_f1(A, ids), micro_f1(B, ids)
    print(f"micro F1      {na}: {fa:.3f}   {nb}: {fb:.3f}   gap: {fb - fa:+.3f}")

    wins = losses = ties = 0
    for i in ids:
        da, db = micro_f1(A, [i]), micro_f1(B, [i])
        if db > da + 1e-9:
            wins += 1
        elif da > db + 1e-9:
            losses += 1
        else:
            ties += 1
    print(f"per document  {nb} better on {wins}, worse on {losses}, tied on {ties} (of {len(ids)})")

    rng = random.Random(args.seed)
    gaps = []
    for _ in range(args.n_boot):
        s = [rng.choice(ids) for _ in ids]
        gaps.append(micro_f1(B, s) - micro_f1(A, s))
    gaps.sort()
    lo, hi = gaps[int(0.025 * len(gaps))], gaps[int(0.975 * len(gaps)) - 1]
    print(f"95% interval  gap between {lo:+.3f} and {hi:+.3f}  (bootstrap over documents, n={args.n_boot})")

    ha, hb = halluc(A, ids), halluc(B, ids)
    print(f"hallucination {na}: {ha:.1%}   {nb}: {hb:.1%}")

    by_lang = defaultdict(list)
    for r in gold:
        by_lang[r["gold"]["language"]].append(r["id"])
    worst = 0.0
    print("per language")
    for lang, li in sorted(by_lang.items()):
        g = micro_f1(B, li) - micro_f1(A, li)
        worst = min(worst, g)
        print(f"   {lang:<9} n={len(li):<3} {na} {micro_f1(A, li):.3f}  {nb} {micro_f1(B, li):.3f}  gap {g:+.3f}")

    clear = lo > 0 and hb <= ha + 1e-9 and worst >= -0.05
    print("\nverdict:", "CLEAR WIN" if clear else "NOT CLEAR",
          "" if clear else "(needs: interval above 0, hallucination not worse, no language down > 0.05)")


if __name__ == "__main__":
    main()
