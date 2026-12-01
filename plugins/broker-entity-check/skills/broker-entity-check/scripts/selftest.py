#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
selftest.py — check the matcher before trusting it.

    python scripts/selftest.py

The cases below are not decoration. The third group exists because an early
version answered "which broker is right for me" with a confident card about
IG: the two-letter name is a substring of "right". Somebody choosing where to
put their savings would have read a specific company's licence details in
answer to a question that never named it. A refusal is always the better
failure, so the matcher is pinned here.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lookup  # noqa: E402

CASES = [
    # (query, expected broker name or None for "must refuse")

    # exact and near-exact
    ("exness",                        "Exness"),
    ("Exness",                        "Exness"),
    ("exn",                           "Exness"),          # typed prefix
    ("vantage markets",               "Vantage"),
    ("kama capital",                  "Kama Capital"),
    ("bbcorp",                        "BBCorp"),

    # Arabic spellings and orthography folding
    ("اكسنس",                         "Exness"),
    ("إكسنس",                         "Exness"),          # hamza
    ("هوت فوركس",                     "HFM (HotForex)"),

    # name inside a real question
    ("is xm regulated in the uae",    "XM"),
    ("xm global limited",             "XM"),
    ("is IG regulated",               "IG"),
    ("is ig safe for a beginner",     "IG"),

    # MUST REFUSE: short names hiding inside ordinary words
    ("which broker is right for me",  None),              # "ig" in "right"
    ("should i trust this signal provider", None),         # "ig" in "signal"
    ("my broker ignores withdrawals", None),

    # MUST REFUSE: ambiguous or no broker named
    ("capital",                       None),
    ("what is the best broker in saudi arabia", None),
    ("they say they are fca regulated", None),
    ("a",                             None),              # too short
]


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    rows = lookup.load()["brokers"]
    failures = 0
    for query, want in CASES:
        got_row, near = lookup.find(rows, query)
        got = got_row["name"] if got_row else None
        if got == want:
            print(f"  ok    {query!r} -> {got or 'refused'}")
        else:
            failures += 1
            print(f"  FAIL  {query!r} -> {got or 'refused'} "
                  f"(expected {want or 'refused'})")

    # every broker must be findable by its own name, or the data is unusable
    for b in rows:
        if lookup.find(rows, b["name"])[0] is not lookup.find(
                rows, b["name"])[0] or lookup.find(rows, b["name"])[0] is None:
            failures += 1
            print(f"  FAIL  own name not findable: {b['name']!r}")

    print(f"\n{len(CASES)} cases + {len(rows)} name round-trips · "
          f"{failures} failure(s)")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
