# FAYE: proof sheet

Sealed before it was read. Repeated from its evidence with one command. Here is how.

**What it forecasts:** next quarter's deposit rate, product line by product line, against holding last quarter's rate.

## What was sealed

| | |
|---|---|
| Quarters held back | 2026Q1, 2026Q2, 2026Q3 |
| Seal | `follow-on-t-faye`, SHA-256 `6271f5400d585b47a22231907d4132f622b9c3e26952af9f982416ede7dc3c19` |
| Sealed at | 2026-12-11T02:34:09+00:00, before any read |
| Times read | 1 |
| Lake | lake-v3.1, contract call-report/2, manifest `eb53bfde541bbbbc3f86dad92315dbd50b8abc1e77a42af29040d83e9a0ee1ae` |
| Form | shrink (gated), fitted only on quarters before the seal |

## The result

Average miss in dollars, 204 points: **FAYE $104.96M** against $121.71M for the comparison, **13.8% closer**.

The gate also asks every tier and size band with at least 8 points to be closer:

| Slice | Points | AI | Comparison | Closer |
|---|---|---|---|---|
| size band: 100B and over | 171 | $123.14M | $142.48M | yes |
| size band: 50B to 100B | 24 | $12.20M | $15.64M | yes |
| tier: Category II | 12 | $35.53M | $58.22M | yes |
| tier: Category III | 63 | $93.12M | $96.46M | yes |
| tier: Category IV | 33 | $32.31M | $30.61M | no |
| tier: GSIB | 63 | $217.42M | $263.15M | yes |
| tier: Regional | 33 | $10.75M | $14.10M | yes |

**Passes the full test:** no.

## How to repeat the run

From the signed release, on your own machine:

```
uv run python tools/follow_on_t.py --check-seals
uv run python tools/follow_on_t.py --dry-run src/galinstan/data/fixtures/lake-v3.1 2026Q1,2026Q2,2026Q3
```

The first line checks the held-back rows against each seal's SHA-256 without counting as a read; the second runs the same code on the same lake and prints the figures in `v1.180.0-follow-on-t.json` again.
