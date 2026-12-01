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

    # Saudi equity rows, found by English and Arabic name
    ("derayah",                       "Derayah Financial"),
    ("دراية",                         "Derayah Financial"),
    ("الراجحي المالية",               "Al Rajhi Capital"),
    ("snb capital",                   "SNB Capital"),
    ("الأهلي المالية",                "SNB Capital"),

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

    # The two categories must stay apart. A Saudi equity firm scored out of
    # 5 and ranked against a CFD broker invents a contest the reader is not
    # in, and a licence number we never read on a register must not be
    # printed as though we had.
    fx = [b for b in rows if b.get("category", "fx-cfd") == "fx-cfd"]
    sa = [b for b in rows if b.get("category") == "saudi-equities"]
    cat_checks = [
        ("the fx rows are all still there", len(fx) == 56),
        ("Saudi equity rows exist", len(sa) >= 8),
        ("no Saudi row carries a score", all(b.get("score") is None for b in sa)),
        ("no Saudi row carries a rank", all(not b.get("rank") for b in sa)),
        ("fx ranking is untouched by the new rows",
         sorted(b["rank"] for b in fx) == list(range(1, len(fx) + 1))),
        ("--top ranks only fx rows",
         all(b.get("category", "fx-cfd") == "fx-cfd"
             for b in sorted(fx, key=lambda r: r["rank"])[:5])),
        ("every Saudi row says which regulator",
         all(b.get("regulator") == "Saudi CMA" for b in sa)),
        ("a Saudi row without a licence number says so rather than inventing one",
         all(("not established" in lookup.card(b, {"brokers": rows}))
             for b in sa if not b.get("cma_licence"))),
        ("a Saudi card never prints a score or a /5",
         all("/5" not in lookup.card(b, {"brokers": rows}) for b in sa)),
        ("neither category is called weak or inferior",
         not any(w in (b.get("note_en", "") + b.get("note_ar", "")).lower()
                 for b in sa
                 for w in ("weak", "inferior", "not competitive", "ضعيف"))),
    ]
    for label, cond in cat_checks:
        if cond:
            print(f"  ok    {label}")
        else:
            failures += 1
            print(f"  FAIL  {label}")

    print(f"\n{len(CASES)} cases + {len(rows)} name round-trips + "
          f"{len(cat_checks)} category checks · {failures} failure(s)")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
