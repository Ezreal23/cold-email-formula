#!/usr/bin/env python3
"""Reusable cold email formula — copy, fill blanks, send."""
import os
from pathlib import Path

ENTRY = """SUBJECTS (pick one)
- quick idea for {{company}}
- saw {{trigger}}
- {{pain}} at {{company}}?
- {{result}}, minus {{pain}}?
- {{first_name}} — 15 min?

EMAIL (opener = line 1)
Hi {{first_name}} — saw {{trigger}} at {{company}}. That usually makes {{pain}} urgent.
{{product}} helps teams like yours get {{result}} without {{pain}}.
Proof: {{proof}} ("{{similar_company}}: {{metric}} down {{number}} in {{timeframe}}").
Open to it? Reply "yes" for a 2-min teardown made for {{company}}, or pick 15 min Tue/Wed/Thu: {{calendar_link}}
— {{sender}}
P.S. Wrong person / not relevant? Reply "no" and I'll close the loop.

FOLLOW-UP (day 3, same thread)
Subject: Re: {{pain}} at {{company}}?
{{first_name}}, one new angle: if {{pain}} costs {{cost}}/month, {{result}} alone usually covers {{product}}. Want the teardown? Yes/no both fine — no reply and I'll assume timing's off.

FILL: trigger=hire/launch/funding; pain=costly problem; result=measurable win; proof=similar customer+number.
"""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
