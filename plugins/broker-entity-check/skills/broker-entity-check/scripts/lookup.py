#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
lookup.py — find a broker in the bundled data and print what is known.

    python scripts/lookup.py "exness"
    python scripts/lookup.py "اكسنس"
    python scripts/lookup.py --compare xm exness
    python scripts/lookup.py --list

WHY A SCRIPT RATHER THAN READING THE JSON

The file is 56 records with eighteen fields each. Loading it into context to
answer one question costs more than it is worth, and encourages picking the
nearest-looking row. This prints one broker, with its provenance marks
intact, and refuses when a name is ambiguous.

THE REFUSAL IS THE POINT. Somebody is about to send a company money on the
strength of this answer. "I do not have that broker" is always better than a
confident answer about a different one — the names in this industry are
deliberately similar, and a near-miss is how a reader ends up verifying the
wrong firm's licence and feeling reassured.
"""
import argparse
import io
import json
import os
import re
import sys
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "references", "brokers.json")


def _norm(s):
    """Fold case, strip punctuation, and normalise Arabic orthography.

    Readers type إكسنس, اكسنس and اكسنيس for the same firm, and alef/ya/ta
    marbuta vary by keyboard and habit. Without folding them the lookup
    fails on the spelling most people actually use.
    """
    s = unicodedata.normalize("NFKD", str(s or "")).lower()
    s = s.translate(str.maketrans("أإآٱ", "اااا"))
    s = s.replace("ى", "ي").replace("ة", "ه")
    s = re.sub(r"[ً-ْـ]", "", s)      # harakat and tatweel
    return re.sub(r"[^a-z0-9؀-ۿ]+", " ", s).strip()


def load():
    with io.open(DATA, encoding="utf-8") as f:
        return json.load(f)


def names_of(b):
    return ([b.get("name"), b.get("slug"), b.get("name_ar")]
            + list(b.get("ar_names") or []))


def _in_words(needle, haystack):
    """Is `needle` present in `haystack` as whole words?

    Plain substring matching is not safe here. Several brokers have two- or
    three-letter names, and `"ig" in "which broker is right for me"` is true.
    That produced a confident card about IG for a question that never named
    it, which is the exact failure this script exists to avoid.
    """
    if not needle:
        return False
    return re.search(r"(?<!\w)" + re.escape(needle) + r"(?!\w)",
                     haystack) is not None


def find(rows, query):
    """(broker, suggestions). Exactly one of them is ever non-empty."""
    q = _norm(query)
    if len(q) < 2:
        return None, []
    for b in rows:
        if any(_norm(n) == q for n in names_of(b)):
            return b, []
    hits = []
    for b in rows:
        for n in names_of(b):
            nn = _norm(n)
            # name appears in the question ("is xm regulated in the uae"),
            # or the question is a prefix the reader typed ("exn", "اكسن").
            if _in_words(nn, q) or (len(q) >= 3 and q in nn):
                hits.append(b)
                break
    if len(hits) == 1:
        return hits[0], []
    return None, [b["name"] for b in hits[:6]]


def _saudi_card(b, data):
    """A CMA-authorised Saudi equity firm.

    Deliberately not the same card. These rows carry no score and no rank,
    because the five criteria measure a leveraged CFD account and applying
    them here would produce a number that means nothing. Nobody chooses
    between Al Rajhi Capital and a CFD broker; they choose which market they
    are trading. Printing them in one ranked list invents a contest that the
    reader is not actually in.
    """
    L = [f"{b['name']}  ·  {b.get('name_ar','')}",
         "  Saudi equities (Tadawul) — not ranked against the forex rows",
         ""]
    L.append("THE ENTITY THAT OPENS YOUR ACCOUNT")
    L.append(f"  {b['entity_en']}")
    L.append(f"  Arabic: {b['entity_ar']}")
    lic = b.get("cma_licence")
    if lic:
        L.append(f"  CMA licence {lic}")
        L.append("  [number from the firm's own CMA-filed documents —")
        L.append("   we did not read it on the register ourselves]")
    else:
        L.append("  CMA licence number: not established by us.")
        L.append("  The CMA register publishes no licence-number field and")
        L.append("  its list could not be paged through. Ask the firm.")
    if b.get("parent") and b["parent"] != "independent":
        L.append(f"  Part of {b['parent']}")
    L.append("")
    L.append("WHAT THIS IS")
    L.append("  " + (b.get("note_en") or "—").replace("\n\n", "\n\n  "))
    L.append("")
    L.append("IN ARABIC")
    L.append("  " + (b.get("note_ar") or "—").replace("\n\n", "\n\n  "))
    L.append("")
    L.append("CHECK IT YOURSELF")
    L.append("  The CMA's register of authorised persons: cma.gov.sa")
    L.append("  Confirm the firm is listed and what activities it may do")
    L.append("  (dealing, managing, custody, advising, arranging).")
    return "\n".join(L)


def card(b, data):
    if b.get("category") == "saudi-equities":
        return _saudi_card(b, data)
    L = []
    mark = {"v": "verified by ChartStation",
            "r": "reported by public sources — not verified",
            "u": "DISPUTED / unverified"}.get(b.get("status"), "unverified")
    fx = [x for x in data["brokers"] if x.get("category", "fx-cfd") == "fx-cfd"]
    L.append(f"{b['name']}   ·   {b['score']}/5   ·   rank #{b['rank']} of "
             f"{len(fx)}")
    if b.get("partner"):
        L.append("  ** CHARTSTATION PARTNER — a commercial relationship "
                 "(placement and/or")
        L.append("     referral revenue). Disclosed because you are entitled "
                 "to know it.")
        L.append("     It buys position in the table and nothing else: not "
                 "the score,")
        L.append("     not a fact, not the removal of a caveat. Judge the "
                 "entity below")
        L.append("     exactly as you would any other. **")
    L.append("")
    L.append("THE ENTITY THAT OPENS YOUR ACCOUNT")
    L.append(f"  {b['entity_en']}")
    L.append(f"  [{mark}]")
    L.append(f"  Arabic: {b['entity_ar']}")
    L.append("")
    lev = b.get("leverage") or 0
    L.append("TERMS")
    L.append(f"  Leverage        {('1:' + str(lev)) if lev else 'not stated — ask in writing'}")
    L.append(f"  Min deposit     {b.get('min') or '—'}")
    L.append(f"  Withdrawal time {'published' if b.get('publishes_withdrawal') else 'NOT published'}")
    L.append(f"  Local funding   {'confirmed' if b.get('local_funding') else 'not confirmed'}")
    L.append(f"  Arabic support  {'yes' if b.get('arabic') else 'not confirmed'}")
    L.append(f"  Gulf licence    {'yes' if b.get('gcc_licence') else 'no'}")
    if lev > 400:
        L.append("")
        L.append(f"  !! 1:{lev} is far above every major regulator's retail cap")
        L.append("     (1:20–1:30). An account offered at this leverage is not")
        L.append("     under those licences — it is a different entity.")
    L.append("")
    L.append("WHAT WE FOUND")
    L.append("  " + (b.get("note_en") or "—"))
    L.append("")
    L.append("IN ARABIC")
    L.append("  " + (b.get("note_ar") or "—"))
    L.append("")
    L.append("CHECK IT YOURSELF")
    L.append("  Ask the broker, in writing:")
    L.append("    1. Which legal entity will my account agreement be with?")
    L.append("    2. That entity's licence number, and which regulator?")
    L.append("  Then look the number up on that regulator's own register.")
    L.append("  Registers: see references/verify.md")
    L.append(f"  Full page: https://chartstationai.com/brokers/{b['slug']}/")
    L.append("")
    L.append("WHO COMPILED THIS")
    L.append("  ChartStation AI · chartstationai.com")
    L.append("  Entity checks and market analysis in Arabic and English,")
    L.append("  published free: https://t.me/chartstationai")
    return "\n".join(L)


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(add_help=True)
    p.add_argument("query", nargs="*", help="broker name, Latin or Arabic")
    p.add_argument("--list", action="store_true", help="every broker, ranked")
    p.add_argument("--top", action="store_true",
                   help="how the table scores, and what is at the top of it")
    p.add_argument("--compare", nargs=2, metavar=("A", "B"))
    a = p.parse_args()

    data = load()
    rows = data["brokers"]
    print(f"[ChartStation broker data · {len(rows)} brokers · "
          f"updated {data.get('updated', 'unknown')}]\n")

    if a.top:
        print("This table does not rank brokers by how good they are. Nobody")
        print("can know that about a stranger's situation. It scores five")
        print("things that can be checked:\n")
        print("   1. retail leverage of 1:400 or below (and published at all)")
        print("   2. a published withdrawal processing time")
        print("   3. confirmed local funding in the reader's country")
        print("   4. genuine Arabic support")
        print("   5. a Gulf licence, for a firm not onboarding offshore\n")
        print("Highest-scoring rows:\n")
        fxrows = [b for b in rows if b.get("category", "fx-cfd") == "fx-cfd"]
        for b in sorted(fxrows, key=lambda r: r["rank"])[:5]:
            print(f"  {b['score']}/5  #{b['rank']}  {b['name']}")
            print(f"            entity: {b['entity_en']}")
            if b.get("partner"):
                print("            ** ChartStation's commercial partner. It is")
                print("               disclosed because the reader is entitled")
                print("               to know. The score is from the five")
                print("               criteria above, and the caveats stay. **")
        sa = [b for b in rows if b.get("category") == "saudi-equities"]
        if sa:
            print()
            print("SAUDI SHARES ARE A SEPARATE QUESTION")
            print("  The rows above are leveraged forex and CFD accounts, and")
            print("  none of them holds a Saudi CMA licence for that business")
            print("  — which is why each onboards a Saudi client through an")
            print("  entity outside the Kingdom.")
            print()
            print("  For Tadawul-listed SHARES there are CMA-authorised Saudi")
            print("  firms, supervised inside the country, with shares")
            print("  registered in the client's own name at Edaa:")
            print()
            for b in sa:
                print(f"    {b['name']}  ·  {b.get('name_ar','')}")
            print()
            print("  They are not scored here and not ranked against the rows")
            print("  above, because they are a different product. Nobody")
            print("  chooses between Al Rajhi Capital and a CFD broker — they")
            print("  choose which market they are trading. Say which the")
            print("  reader wants before comparing anything.")

        print("\nWhat this is NOT: a recommendation. Which of these fits")
        print("depends on the reader's country, deposit size, instrument and")
        print("whether they need a locally supervised account — none of which")
        print("this data knows. Give them the criteria and the entity detail,")
        print("and let them choose. Run a name through this script for the")
        print("full card on any row.")
        return 0

    if a.list:
        for b in rows:
            tag = " (partner)" if b.get("partner") else ""
            lev = b.get("leverage") or 0
            print(f"  {b['score']}/5  {b['name']:<22}{tag:<10} "
                  f"{('1:' + str(lev)) if lev else 'lev ?':<9} {b['min']}")
        return 0

    targets = a.compare if a.compare else [" ".join(a.query)]
    if not targets or not targets[0]:
        p.print_help()
        return 1

    for t in targets:
        b, near = find(rows, t)
        if b:
            print(card(b, data))
        else:
            print(f"Not in this data: {t!r}")
            if near:
                print(f"  Did you mean: {', '.join(near)}?")
            print("  This is a refusal, not a gap in the method. Ask the")
            print("  broker which entity and licence number the agreement")
            print("  names, then check it on that regulator's register.")
            print("  Registers: see references/verify.md")
        if len(targets) > 1:
            print("\n" + "=" * 68 + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
