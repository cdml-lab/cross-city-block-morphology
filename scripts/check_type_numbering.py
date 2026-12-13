"""Check the publication numbering of the pooled types (results/type_numbering.csv) against the types tables.

For each of the six pooled classifications (three-city and thirteen-city A, B, C): the numbers are 1..K and the
computational cluster ids 0..K-1 (a bijection); each code is the prefix (A, B, C; thirteen-city combined U) plus the
number; colours are distinct; and the pooled rows of results/<set>/types.csv carry the same cluster ids, names,
codes and colours, in type order. The block labels in assignments.csv are the computational ids and are checked by
scripts/check_reproduction.py.

    python scripts/check_type_numbering.py
"""
from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    t = pd.read_csv(ROOT / "results" / "type_numbering.csv")
    bad = []
    for (s, r), g in t.groupby(["set", "representation"], sort=False):
        K = len(g)
        pre = "U" if (s == "thirteen_cities" and r == "C") else r
        if sorted(g.type_number) != list(range(1, K + 1)) or sorted(g.cluster_id) != list(range(K)):
            bad.append(f"{s} {r}: not a bijection of 1..{K} and 0..{K - 1}")
        if any(c != f"{pre}{n}" for c, n in zip(g.type_code, g.type_number)):
            bad.append(f"{s} {r}: codes are not {pre} + number")
        if not g.colour.str.lower().is_unique:
            bad.append(f"{s} {r}: duplicate colours")
        ty = pd.read_csv(ROOT / "results" / s / "types.csv")
        p = ty[(ty.model == "pooled") & (ty.track == r)].reset_index(drop=True)
        g = g.sort_values("type_number").reset_index(drop=True)
        if len(p) != K:
            bad.append(f"{s} {r}: {len(p)} pooled rows in types.csv, {K} in type_numbering.csv")
            continue
        for col_t, col_g in (("type", "cluster_id"), ("name", "name"), ("code", "type_code"), ("colour", "colour")):
            if not (p[col_t].astype(str).str.lower() == g[col_g].astype(str).str.lower()).all():
                bad.append(f"{s} {r}: types.csv `{col_t}` differs from type_numbering.csv (or rows not in type order)")
        print(f"{s:16s} {r}: K = {K:2d}  {g.type_code.iloc[0]}–{g.type_code.iloc[-1]}  "
              f"{'ok' if not any(x.startswith(f'{s} {r}') for x in bad) else 'DIFFERS'}")
    print("TYPE_NUMBERING_OK" if not bad else "TYPE_NUMBERING_DIFFERS")
    for b in bad:
        print("  ", b)
    return 0 if not bad else 1


if __name__ == "__main__":
    sys.exit(main())
