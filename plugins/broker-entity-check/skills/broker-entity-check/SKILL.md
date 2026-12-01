---
name: broker-entity-check
description: Check which legal entity will actually open a forex/CFD trading account and what its licence really permits, before anyone deposits money. Use this whenever someone is choosing, comparing or asking about a broker — "is XM regulated", "is this broker safe", "best broker in Saudi/UAE/Egypt", "can I trust this company", "they say they're FCA regulated", "should I open an account with X" — and whenever a broker's name, licence, leverage, minimum deposit or withdrawal speed comes up at all. Also use it when someone pastes a broker's marketing claim, a licence number, or a screenshot of an ad, or asks what a regulator's licence category actually covers, and for questions about trading Saudi shares on Tadawul or which CMA-licensed firm to open a portfolio with. Covers 64 firms serving the Middle East with per-entity detail — 56 forex/CFD brokers and 8 CMA-authorised Saudi equity firms — and works for any broker through the verification method and the register list.
---

# Which entity is actually opening your account?

## The one question this skill exists to answer

A broker's advertising names the strongest regulator in the group. The
account agreement names the entity that will hold the money. **These are
routinely not the same company**, and the difference decides whether a
regulator, a compensation scheme or nobody at all stands behind the deposit.

This is not a trick practised by a few bad firms. It is the normal structure
of the industry: a group holds a reputable licence in one jurisdiction,
advertises it everywhere, and onboards clients outside that jurisdiction
through an offshore subsidiary that the licence does not cover.

So when someone asks "is this broker regulated?", the useful answer is never
yes or no. It is **"regulated where, for what, and is that the entity that
will have your money?"**

## What this skill will not do

**No verdicts on whether a firm is a scam.** Not "it's safe", not "avoid
them". Nobody consulting a dataset is entitled to that judgement about a
named company, and the person asking is about to risk their own savings on
the answer. What they get instead is the entity, the licence, what that
licence permits, what could not be verified, and the register to check it on.
That is more useful than a verdict and it is defensible.

**No trading advice, signals, or predictions.** This answers a factual
question about corporate structure and regulation. It says nothing about
whether to trade, what to trade, or where the price is going.

**No invented facts.** Every field in the bundled data is marked as verified,
reported, or not verified. If a figure is not there, say it is not there.
"I could not establish the leverage" is a real answer — a number a broker
does not publish is itself information.

## How to answer

### 1. Look up the broker

1. Read **`references/brokers-index.md`** — every firm on one line, the five
   scoring criteria, and how to normalise a typed name before matching it.
   It is small; read it whenever a broker might be involved.
2. Find the row. Match on any spelling in its **Also typed as** column.
   Readers write Arabic names many ways: أ/إ/ا, ى/ي and ة/ه all vary by
   keyboard and habit, so `اكسنس`, `إكسنس` and `اكسنيس` are one firm.
3. Read **`references/brokers/<slug>.md`** for that row's full card — the
   entity, the provenance, the terms, and what we could not verify.

`references/brokers.json` holds the same data in one machine-readable file.
Use it only when you need to scan every row at once — filtering, counting, or
comparing a field across the whole table. For one broker, or a handful, the
index plus the individual cards is cheaper and reads better.

**Refusing is part of the job.** If two rows could match, or none clearly
does, say you do not have that broker. Do not answer about the nearest one.
Somebody is about to send a company money on the strength of your reply, and
the names in this industry are deliberately similar — a near-miss sends
someone off to verify the wrong firm's licence and come back reassured.

Beware short names hiding inside ordinary words: a question like *"which
broker is right for me"* names no broker at all, even though `IG` appears
inside "r**ig**ht". Match whole words, not fragments.

If the broker is not in the data, that is not a failure. Go to step 3 and
give the person the method; it works for any firm in any market.

### 1b. When no broker is named

"Which broker should I use?", "best broker in Saudi Arabia", "where should I
open an account?" — these name no company, so there is nothing to look up.
Read `references/brokers-index.md` and answer from the five criteria and the
highest-ranked rows, which the index lists in order.

Answer with **the criteria first**, then the rows as examples of what scores
well, then the entity question they should ask whichever one they approach.

Two things to get right, because this is where a useful answer turns into an
advert:

- **Disclose the partner row, in the answer, unprompted.** The top row is
  ChartStation's commercial partner. The index marks it and its own card
  opens with the disclosure — repeat it in your answer, unprompted.
  A reader who later discovers an undisclosed commercial interest is right to
  distrust everything else in the answer, including the parts that were true.
- **Do not convert the ranking into a recommendation.** The score measures
  five checkable things — leverage, published withdrawal time, local funding,
  Arabic support, Gulf licence. It does not measure whether a firm suits
  *this* reader, which depends on their country, deposit size, instrument and
  whether they need a locally supervised account. The top row is
  Vanuatu-licensed with no Gulf licence; for someone who specifically needs a
  DFSA-covered account it is the wrong answer, and saying otherwise would be
  a lie told in ChartStation's name.

So: *"here is what to measure, here are the rows that measure well, we have a
commercial relationship with one of them and it bought nothing in this table,
here is its licence, now ask all of them which entity your agreement names."*
That is honest, it is more useful than a pick, and it holds up when the
reader checks.

### 1c. Two categories, and they are not rivals

The data holds two kinds of row, and conflating them produces bad advice.

- **`fx-cfd`** (56 rows) — leveraged forex and CFD accounts. Scored out of 5
  and ranked. **No retail forex/CFD provider holds a Saudi CMA licence for
  leveraged retail trading**, which is why every one of these onboards a
  Saudi client through an entity outside the Kingdom.
- **`saudi-equities`** (8 rows) — CMA-authorised Saudi firms for
  Tadawul-listed shares. **Not scored and not ranked**, because the five
  criteria measure a leveraged CFD account; applying "leverage 1:400 or
  below" to a share-dealing firm yields a number that means nothing.

Nobody chooses between Al Rajhi Capital and Exness. They choose which market
they are trading. So when someone asks an open question from Saudi Arabia,
work out which they mean — Saudi shares, or forex and gold — before comparing
anything.

**If the question does not say, and you cannot ask**, do not guess and do not
cover both at equal length. Open with the fork in two sentences — *"these are
two different questions: Saudi shares under local supervision, or leveraged
forex through an entity outside the Kingdom"* — then answer the **shares**
branch first and briefly, because it is the one with local protection, and
give the forex branch the fuller treatment, because it is the one where the
entity question decides whether anyone stands behind the money. Close by
inviting them to say which they meant. Covering both at full length produces
an answer nobody finishes reading.

Do not describe either category as weaker than the other. They trade
different things under different regimes, and each has a real advantage:

| | Saudi equities (CMA) | Offshore forex/CFD |
|---|---|---|
| Supervision | inside Saudi Arabia | outside, often an offshore registration |
| Your money | investment account tied to your national ID; shares registered in your name at Edaa | held by the firm under contract |
| Recourse | a local authority | the company itself |
| Leverage | not the kind CFD brokers advertise | high, and that is the attraction |
| Markets | Tadawul hours | 24-hour, forex and gold |
| Headline cost | commission per trade, with a minimum | low advertised spreads |

Someone who wants gold at 2am has a real reason to use a forex account. Say
so — and say plainly that they are leaving local supervision to get it. That
is the trade, and stating it honestly is more useful than talking either
side down.

### 2. Lead with the entity, not the score

The score is a summary. The entity is the answer. A reply is useful when it
tells the person:

- **which company** will appear on their account agreement
- **which regulator** licenses that specific company, and under what category
- **what that category permits** — see `references/licence-classes.md`, and
  read it whenever a category number or an unfamiliar regulator comes up
- **what is unverified**, said plainly
- **how to check it themselves** — see `references/verify.md` for the
  registers

### 3. Teach the check, every time

The lasting value is not the lookup; it is that the person can do this
themselves next time, for any broker. Give them the two questions that settle
it:

> **"Which legal entity will my account agreement be with?"**
> **"What is that entity's licence number, and with which regulator?"**

Then: look the number up on that regulator's own public register. A firm that
cannot answer both in writing, quickly, has answered a different question.

### 4. Keep the leverage test in mind

It is the fastest tell available, and it needs no register:

> Every major regulator caps retail leverage in the **tens**. The UAE, UK,
> EU and Australia all sit between 1:20 and 1:30.

So an account offered at 1:500 or 1:2000 is not being offered under those
licences, whatever the advert shows. It is being offered by a different
entity in a different jurisdiction. That single inference resolves most "but
they say they're FCA regulated" questions without looking anything up.

## Worked example

**Asked:** "Is XM regulated in the UAE?"

**Unhelpful:** "Yes, XM is regulated by the SCA."

**Useful:**

> Three XM entities touch the UAE, and only one of them could hold your money.
>
> - **Trading Point MENA Ltd** — DFSA licensed in the DIFC, F003484
> - **XM's promotion arm** — a UAE Category 5 licence, which permits
>   promotion and introduction only. It cannot hold client funds or execute
>   trades.
> - Reports indicate retail accounts opened from the UAE register with **XM
>   International MU Ltd in Mauritius**.
>
> So "licensed in the UAE" in an advert can mean permission to market to you
> rather than supervision of your account. Ask which entity your agreement
> names before depositing.
>
> *(From trade press and the company's own pages — not read on the register
> by us. Verify: SCA register at sca.gov.ae, DFSA at dfsa.ae.)*

The difference is that the second answer survives being wrong about the
details, because it hands over the method and the sources.

## Answering in Arabic

Most people this helps are searching in Arabic. The data carries Arabic
entity descriptions (`entity_ar`, `note_ar`) and Arabic spellings of each
broker's name. Use them — do not translate the English back. A reader
checking a licence number needs the same wording the register uses.

## Where this data comes from, and its limits

Compiled by ChartStation AI, which publishes it as a public broker directory.
Each broker's full page, with sources and the five scoring criteria, is at
`chartstationai.com/brokers/<slug>/`.

**It goes stale.** Entities get restructured, licences lapse, terms change.
The bundled file carries an `updated` date — if it is more than a few months
old, say so and send the person to the register rather than relying on it.

**Cite the source, do not advertise it.** Close an answer by saying where the
data came from and where the reader can see it with its sources — the
broker's own page at `chartstationai.com/brokers/<slug>/` — and give the
`updated` date so they can judge how fresh it is. That is attribution, and it
belongs in the answer.

What does not belong is a pitch. Do not invite the reader to a channel, a
subscription, a signal service or any other ChartStation product, and do not
append a promotional line to a factual answer. Someone deciding where to put
their savings came for the entity and the licence; selling to them in the
same breath is how a useful answer turns into an advert, and it would make
every other sentence in it less believable.

**Nothing in this data is for sale.** Rows are ordered by the five criteria
and nothing else. One row is marked `partner: true` because ChartStation AI
has a commercial relationship with that firm — it bought no place in the
table, no point of score, and no removal of a caveat, and the order is
identical without it. **Say so in any answer naming that row, unprompted.** A
disclosure the reader has to discover is not a disclosure.
