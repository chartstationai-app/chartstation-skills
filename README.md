# ChartStation skills for Claude

Tools for people deciding where to open a trading account.

## broker-entity-check

A broker's advertising names the strongest regulator in the group. The
account agreement names the entity that will hold the money. **These are
routinely not the same company**, and the difference decides whether a
regulator, a compensation scheme, or nobody at all stands behind the deposit.

This skill answers the question that actually matters — *which entity, under
which licence, permitted to do what* — rather than "regulated: yes/no".

It carries entity-level detail on 64 firms serving the Middle East — 56
forex/CFD brokers and 8 CMA-authorised Saudi equity firms — in Arabic and
English, and a verification method that works for any firm in any market:
the regulator registers, what each licence category permits, and the two
questions to put to a broker in writing.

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

### The data

Everything is plain Markdown and JSON — no code to run, nothing to install
beyond the plugin.

| | |
|---|---|
| `references/brokers-index.md` | every broker on one line, with the Arabic spellings each is known by |
| `references/brokers/<slug>.md` | the full card for one broker |
| `references/brokers.json` | the same data, machine-readable |
| `references/verify.md` | regulator registers, and how to search each one |
| `references/licence-classes.md` | what each licence category actually permits |

The skill is told to refuse rather than guess when a name is ambiguous.
Answering about the wrong company is worse than answering about none:
somebody is about to send money on the strength of it, and the names in this
industry are deliberately similar.

### Two categories, deliberately not ranked together

56 forex/CFD rows are scored out of 5 and ranked. 8 CMA-authorised Saudi
equity firms are **not** — they trade Tadawul-listed shares under Saudi
supervision, which is a different product, not a weaker version of one.
Nobody chooses between Al Rajhi Capital and a CFD broker; they choose which
market they are trading.

### Where the data comes from, and what is disclosed

Compiled by [ChartStation AI](https://chartstationai.com), which publishes it
as a public broker directory. Each broker's full page, with sources and the
five scoring criteria, is at `chartstationai.com/brokers/<slug>/`.

**Ordering.** Rows are ordered by the five criteria and nothing else. No firm
pays for a place in this table, for a point of score, or to have a caveat
left out.

One row is marked `partner: true` because ChartStation AI has a commercial
relationship with that firm. It is marked so the reader knows, and it changed
neither the score nor the order — that row ranks first because it is the only
entry of 56 that both publishes a withdrawal time and has confirmed local
funding, and the table is identical with the relationship removed. The skill
discloses it in every answer where the row appears, because a disclosure the
reader has to discover is not a disclosure.

**No promotion in answers.** The skill cites where the data came from and
stops there. It does not invite the reader to a channel, a subscription or
any other product.

The data goes stale. Entities get restructured and licences lapse. The file
carries an `updated` date, and the skill is told to send people to the
regulator's register rather than lean on it when it is old.

### Licence

MIT. The broker data is published for public reference; it is not financial
advice, and nothing in it is a recommendation to use any firm.
