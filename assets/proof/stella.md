# STELLA, 50 billion to 100 billion banks: proof sheet

Sealed before it was read. Repeated from its evidence with one command. Here is how.

**What it forecasts:** next quarter's commercial real estate net charge-offs, against carrying last quarter forward.

## What was sealed

| | |
|---|---|
| Quarters held back | 2026Q1, 2026Q2, 2026Q3 |
| Seal | `follow-on-t-stella`, SHA-256 `021679ee09e3d4d90c92928b061e12a735e6fc667e7b4caa7d0404a6f78785fe` |
| Sealed at | 2026-12-11T02:34:09+00:00, before any read |
| Times read | 1 |
| Lake | lake-v3.1, contract call-report/2, manifest `eb53bfde541bbbbc3f86dad92315dbd50b8abc1e77a42af29040d83e9a0ee1ae` |
| Form | band_2a (gated), fitted only on quarters before the seal |

## The result

Average miss in dollars, 36 points: **STELLA $0.65M** against $0.88M for the comparison, **26.2% closer**.

The gate also asks every tier and size band with at least 8 points to be closer:

| Slice | Points | AI | Comparison | Closer |
|---|---|---|---|---|
| size band: 50B to 100B | 36 | $0.65M | $0.88M | yes |
| tier: Regional | 36 | $0.65M | $0.88M | yes |

**Passes the full test:** yes.

## How to repeat the run

From the signed release, on your own machine:

```
uv run python tools/follow_on_t.py --check-seals
uv run python tools/follow_on_t.py --dry-run src/galinstan/data/fixtures/lake-v3.1 2026Q1,2026Q2,2026Q3
```

The first line checks the held-back rows against each seal's SHA-256 without counting as a read; the second runs the same code on the same lake and prints the figures in `v1.180.0-follow-on-t.json` again.
