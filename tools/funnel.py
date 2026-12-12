"""The weekly sales funnel (Hormozi item 16, approved by Antwain 2026-12-11).

Reads the tracker Cowork keeps on the Drive, one row per event, and writes one page: each week's count at each stage,
by channel, and the share of banks that moved from one stage to the next. Standard library only, like the site.

    python3 tools/funnel.py TRACKER.csv OUT.md

The tracker, `galinstan-funnel/1`, a CSV whose first line is `# galinstan-funnel/1`:

    date,bank,stage,channel,note

`date` is YYYY-MM-DD; `stage` one of STAGES; `channel` one of CHANNELS. A bank counts once per stage, at the first date
it reached it. `request` is a bank asking through the site form (Cowork's K167 reply, ask 205); a reading sent
unasked starts at `reading_sent`, so the request to reading step counts only the banks that asked.
"""

from __future__ import annotations

import csv
import datetime
import pathlib
import sys
from collections import defaultdict

FORMAT = "galinstan-funnel/1"
STAGES = ("request", "reading_sent", "reply", "call", "pilot", "converted")
OTHER = ("lost",)
CHANNELS = ("warm", "cold", "content", "referral", "partner", "site")


def read(path: pathlib.Path) -> tuple[list[dict], list[str]]:
    lines = path.read_text(encoding="utf-8-sig").splitlines()
    if not lines or lines[0].strip() != f"# {FORMAT}":
        return [], [f"{path.name}: the first line declares the format, # {FORMAT}"]
    rows, problems = [], []
    for n, r in enumerate(csv.DictReader(lines[1:]), 3):
        try:
            day = datetime.date.fromisoformat(r["date"])
        except (ValueError, TypeError, KeyError):
            problems.append(f"line {n}: date is YYYY-MM-DD")
            continue
        if r.get("stage") not in STAGES + OTHER:
            problems.append(f"line {n}: stage is one of {', '.join(STAGES + OTHER)}")
            continue
        if r.get("channel") not in CHANNELS:
            problems.append(f"line {n}: channel is one of {', '.join(CHANNELS)}")
            continue
        if not (r.get("bank") or "").strip():
            problems.append(f"line {n}: bank is named")
            continue
        rows.append({"date": day, "bank": r["bank"].strip(), "stage": r["stage"], "channel": r["channel"]})
    return rows, problems


def first_reached(rows: list[dict]) -> dict[tuple[str, str], dict]:
    out: dict[tuple[str, str], dict] = {}
    for r in sorted(rows, key=lambda r: r["date"]):
        out.setdefault((r["bank"], r["stage"]), r)
    return out


def week(d: datetime.date) -> str:
    return (d - datetime.timedelta(days=d.weekday())).isoformat()


def build(rows: list[dict]) -> dict:
    first = first_reached(rows)
    by_week: dict[str, dict[str, int]] = defaultdict(lambda: defaultdict(int))
    by_channel: dict[str, dict[str, int]] = defaultdict(lambda: defaultdict(int))
    banks: dict[str, set[str]] = defaultdict(set)
    for (bank, stage), r in first.items():
        by_week[week(r["date"])][stage] += 1
        if stage in STAGES:
            by_channel[r["channel"]][stage] += 1
        banks[stage].add(bank)
    steps = [{"from": a, "to": b, "banks": len(banks[a]), "moved": len(banks[a] & banks[b]),
              "share": None if not banks[a] else len(banks[a] & banks[b]) / len(banks[a])}
             for a, b in zip(STAGES, STAGES[1:])]
    return {"weeks": {w: dict(v) for w, v in sorted(by_week.items())},
            "channels": {c: dict(v) for c, v in sorted(by_channel.items())},
            "totals": {s: len(banks[s]) for s in STAGES + OTHER}, "steps": steps}


def render(f: dict, source: str) -> str:
    cols = STAGES + OTHER
    head = "| " + " | ".join(("Week of",) + tuple(c.replace("_", " ") for c in cols)) + " |"
    rule = "|" + "---|" * (len(cols) + 1)
    L = ["# The sales funnel, week by week", "", f"From `{source}`. Each bank counts once per stage, at the first date it "
         "reached it.", "", "## Totals", "", head.replace("Week of", "All weeks"), rule,
         "| All | " + " | ".join(str(f["totals"][c]) for c in cols) + " |", "", "## Stage to stage", "",
         "| From | To | Banks | Moved on | Share |", "|---|---|---|---|---|"]
    for s in f["steps"]:
        share = "n/a" if s["share"] is None else f"{s['share']:.0%}"
        L.append(f"| {s['from'].replace('_', ' ')} | {s['to'].replace('_', ' ')} | {s['banks']} | {s['moved']} | {share} |")
    L += ["", "## By week", "", head, rule]
    L += ["| " + w + " | " + " | ".join(str(v.get(c, 0)) for c in cols) + " |" for w, v in f["weeks"].items()]
    L += ["", "## By channel", "", "| Channel | " + " | ".join(c.replace("_", " ") for c in STAGES) + " |",
          "|" + "---|" * (len(STAGES) + 1)]
    L += ["| " + ch + " | " + " | ".join(str(v.get(c, 0)) for c in STAGES) + " |" for ch, v in f["channels"].items()]
    return "\n".join(L) + "\n"


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print(__doc__)
        return 2
    src, out = pathlib.Path(argv[0]), pathlib.Path(argv[1])
    rows, problems = read(src)
    for p in problems:
        print(f"Problem     {p}")
    out.write_text(render(build(rows), src.name), encoding="utf-8")
    print(f"Wrote       {out}  ({len(rows)} events)")
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
