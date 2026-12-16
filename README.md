# Tapestry from First Principles

A draft that rebuilds the core of the Tapestry protocol from the ground up: things, sets, concepts, the graph that stands for them, and the observers who judge it. It depends on no wire format, so it has no event kinds, tags or relays. A separate document for the nostr implementation comes later.

**Status:** a draft under review. It is not an official Tapestry document, and in places it disagrees with the ones that are. Section 10 of the treatise lists where. The larger open questions are this repo's issues.

## What is here

| Path | What it is |
| --- | --- |
| [treatise.md](treatise.md) | The text, one numbered line per line of the file. This is the file to edit |
| [treatise-linked.md](treatise-linked.md) | The text to read. Each defined term links to its glossary entry, and each line number in brackets links to that line. Generated |
| [glossary.md](glossary.md) | Every defined term in alphabetical order, with the line that introduces it. Generated |
| [figures/running-example.svg](figures/running-example.svg) | The diagram in section 7 |
| [scripts/build.py](scripts/build.py) | Builds the two generated pages from treatise.md |
| [scripts/check.py](scripts/check.py) | Checks the numbering, the citations, and that the generated pages are up to date |

## The bar

- A reader with 10th to 12th grade maths and set theory can follow it. No graduate vocabulary.
- Simple terms: one term has one meaning, and one relation has one verb.
- Each line rests only on lines that come before it.
- It describes the protocol as it is. Where it makes a choice Tapestry's documents do not, section 10 says so.

## How to change it

1. One numbered line stays on one line of the file, so a review comment or a diff lands on a single proposition.
2. Changes go through a pull request. Say which lines change and why.
3. Line numbers stay as they are while the text is under review, so comments and citations keep pointing at the same line. A removed line leaves a gap. A clean renumbering happens once, at the end.
4. A question to settle before the text can change is an issue, not a pull request.
5. Never edit `glossary.md` or `treatise-linked.md` by hand. Both are built from `treatise.md`. After any change to the text, build them again and commit them with the change:

```bash
python3 scripts/build.py
```

6. Run the check before you push:

```bash
python3 scripts/check.py
```

It fails when a number is used twice, lines are out of order, a cited line does not exist, a theorem rests on a later line, section 10's counts are wrong, or a generated page is out of date. It warns when a line's text points forward to a later line.

A term gets a glossary entry when a labelled line puts it in **bold**. The build links the first use of each term in every line. A few common words are left unlinked where they are used in their ordinary sense, and `scripts/build.py` lists them.

## Sources

The documents the text draws on are listed at its end. The older ones (tapestry-cli's `docs/NORMALIZATION.md` and glossary, March 2026) are behind the Tapestry Bible and the protocol drafts in places; where they differ, the newer documents hold.

## License

GNU Affero General Public License v3.0. The full text is in [LICENSE](LICENSE).
