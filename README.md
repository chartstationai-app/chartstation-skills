# ChartStation skills for Claude

Tools for people deciding where to open a trading account.

## broker-entity-check

A broker's advertising names the strongest regulator in the group. The
account agreement names the entity that will hold the money. **These are
routinely not the same company**, and the difference decides whether a
regulator, a compensation scheme, or nobody at all stands behind the deposit.

This skill answers the question that actually matters — *which entity, under
which licence, permitted to do what* — rather than "regulated: yes/no".

It carries entity-level detail on 56 brokers serving the Middle East, in
Arabic and English, and a verification method that works for any broker in
any market: the regulator registers, what each licence category permits, and
the two questions to put to a broker in writing.

What it will not do: call a firm a scam, give trading advice, or invent a
figure it does not have.

### Install

```bash
claude plugin marketplace add chartstationai-app/chartstation-skills
claude plugin install broker-entity-check@chartstation
```

(The `@chartstation` is the marketplace's own name from
`.claude-plugin/marketplace.json`, not the repository name — they do not have
to match.)

Then just ask — "is XM regulated in the UAE?", "هل اكسنس مرخص؟", "they say
they're FCA regulated and offer 1:500, is that real?"

### Using the data directly

```bash
python skills/broker-entity-check/scripts/lookup.py "exness"
python skills/broker-entity-check/scripts/lookup.py "اكسنس"
python skills/broker-entity-check/scripts/lookup.py --top
python skills/broker-entity-check/scripts/lookup.py --compare xm exness
python skills/broker-entity-check/scripts/selftest.py
```

The lookup refuses rather than guessing when a name is ambiguous. Answering
about the wrong company is worse than answering about none: somebody is about
to send money on the strength of it, and the names in this industry are
deliberately similar.

### Where the data comes from, and what is disclosed

Compiled by [ChartStation AI](https://chartstationai.com), which publishes it
as a public broker directory. Each broker's full page, with sources and the
five scoring criteria, is at `chartstationai.com/brokers/<slug>/`.

One row is marked `partner: true` — a commercial relationship with
ChartStation. It buys position in the published table and nothing else: not
the score, not a fact, not the removal of a caveat. The skill discloses it in
every answer where that row appears, because a disclosure the reader has to
discover is not a disclosure.

The data goes stale. Entities get restructured and licences lapse. The file
carries an `updated` date, and the skill is told to send people to the
regulator's register rather than lean on it when it is old.

### Licence

MIT. The broker data is published for public reference; it is not financial
advice, and nothing in it is a recommendation to use any firm.
