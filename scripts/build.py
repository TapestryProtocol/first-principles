#!/usr/bin/env python3
"""Build the two generated pages from treatise.md.

  glossary.md         every term the treatise introduces in bold, in alphabetical
                      order. Each entry repeats the line that introduces the term,
                      word for word, and links to that line.
  treatise-linked.md  the treatise as a reading copy. Each defined term links to its
                      glossary entry, once in each line, and each line number in
                      brackets links to that line.

treatise.md is the only file to edit. Run this after every change to it:

  python3 scripts/build.py           write both pages
  python3 scripts/build.py --check   exit 1 if either page is out of date

scripts/check.py runs the same test, so a stale page fails the check.
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SOURCE = "treatise.md"
GLOSSARY = "glossary.md"
LINKED = "treatise-linked.md"

NUM = r"\d+(?:\.\d+)?"
LINE = re.compile(r"^\*\*(%s)\*\* \*(\w+)(?: \(([^)]*)\))?\.\*\s*(.*)$" % NUM)
PREFIX = re.compile(r"^\*\*(%s)\*\* (?:\*\w+(?: \([^)]*\))?\.\*\s*)?" % NUM)
BOLD = re.compile(r"\*\*([^*]+)\*\*")
CITES = re.compile(r"\(((?:%s)(?:(?:, | to )(?:%s))*)\)" % (NUM, NUM))

# How a term is headed in the glossary, where that differs from the bold text.
HEADING = {
    "elements": "element",
    "claims": "claim",
    "stand for": "stands for",
    "of": "of (a tapestry)",
    "the concept of": "the concept of (a concept node)",
    "the set of": "the set of (a set node)",
    "place": "places",
    "state": "states",
    "stated": "stated (of an edge)",
    "graph of": "graph of (a context)",
    "units": "unit",
}

# Terms that get an entry but are never linked from running text: the words are
# too common to tell the defined sense from the ordinary one.
# "Stated" is linked to "states" (4.0), which is the sense of nearly every use.
NO_LINK = {"of", "the concept of", "the set of", "the relation of", "the condition of", "stated", "graph of"}

# Verbs. A verb is matched in its other forms as well as the one in bold.
VERBS = {
    "claims": ["claim", "claimed"],
    "entails": ["entail", "entailed"],
    "chains": ["chain"],
    "passes through": ["pass through"],
    "joins": ["join", "joined"],
    "stand for": ["stands for", "standing for", "stood for"],
    "includes": ["include", "included", "including"],
    "satisfies": ["satisfy", "satisfied", "satisfying"],
    "admits": ["admit", "admitted"],
    "meets": ["meet"],
    "subsumes": ["subsume", "subsumed", "subsumption"],
    "state": ["states", "stating", "stated"],
    "accepts": ["accept", "accepted", "accepting"],
    "place": ["places", "placed", "placing"],
    "runs from": ["run from"],
    "lies on": ["lie on"],
    "belongs to": ["belong to"],
    "fulfils": ["fulfil", "fulfilled"],
    "contradict": ["contradicts"],
    "conflict": ["conflicts"],
    "adopts": ["adopt", "adopted"],
    "is an entry for": ["are entries for"],
    "suffices for": ["suffice for"],
    "calls for": ["call for", "calling for", "called for"],
    "bars": ["bar", "barring", "barred"],
    "suggests": ["suggest", "suggesting", "suggested"],
    "prescribes": ["prescribe", "prescribing", "prescribed"],
    "forbids": ["forbid", "forbidding", "forbidden"],
    "points to": ["point to", "pointing to"],
    "fill": ["fills", "filled", "filling"],
    "precedes": ["precede", "preceded", "preceding"],
    "spans": ["span", "spanned", "spanning"],
    "reads through at its source": ["read through at its source"],
    "reads through at its target": ["read through at its target"],
    "reads through": ["read through"],
    "holds in": ["hold in", "held in", "holding in"],
    "computed": [],
    "integrated": [],
}

# Describing words, matched only as written.
AS_WRITTEN = {
    "definite", "true", "false", "meaningless", "explicit", "implicit", "finite",
    "checkable", "valid", "well-formed", "a kind of", "by subset", "by element",
    "on record", "has as its extension", "property-of", "schema-of", "loose consensus",
    "narrower", "unless excepted",
    "inverse-of", "domain-of", "range-of",
    "earlier than", "later than", "as of", "immediately precedes",
    "condition-of", "relational", "complete",
    "kind-of", "same-as", "existential",
    "made within", "outright",
    "units long", "in all", "units after", "units before",
}

# Plurals that the usual rule gets wrong.
PLURAL = {"degree of trust": "degrees of trust", "part of speech": "parts of speech",
          "edge in a context": "edges in a context"}

# Phrases in which a defined word is not used in its defined sense and is left
# alone. These two are names of meta-concepts, quoted from Tapestry's documents (8.23).
# The treatise uses a bold term in one sense only, so a new entry here is a fault
# in the text: reword the line instead.
ORDINARY = ['"relationship type"', '"node type"']


def slug(heading):
    return re.sub(r"[^a-z0-9]+", "-", heading.lower()).strip("-")


def read_terms(text):
    """Every bold term in a labelled line: (written, heading, number, raw line)."""
    terms = []
    for raw in text:
        m = LINE.match(raw)
        if not m:
            continue
        for written in BOLD.findall(m.group(4)):
            heading = HEADING.get(written, written[0].lower() + written[1:])
            terms.append((written, heading, m.group(1), raw))
    return terms


def forms(written):
    """The spellings under which a term is linked."""
    base = written[0].lower() + written[1:]
    if written in NO_LINK:
        return []
    if written in VERBS:
        return [base] + VERBS[written]
    if base in AS_WRITTEN:
        return [base]
    if base in PLURAL:
        return [base, PLURAL[base]]
    if base.endswith("s") and not base.endswith("ss"):
        return [base, base[:-1]]            # in bold as a plural: "elements"
    if base.endswith("y") and base[-2] not in "aeiou":
        return [base, base[:-1] + "ies"]
    if base.endswith(("ss", "x", "ch", "sh")):
        return [base, base + "es"]
    return [base, base + "s"]


def build_matcher(terms):
    """One pattern for every form, longest first, and a map from form to heading.

    "Tapestry" with a capital is the team's system (4.12) and is never linked.
    """
    by_form = {}
    for written, heading, _, _ in terms:
        for f in forms(written):
            by_form.setdefault(f, heading)
    alternatives = sorted(by_form, key=len, reverse=True)
    ordinary = "|".join(re.escape(p) for p in ORDINARY)
    pattern = re.compile(
        r"(?P<skip>`[^`]*`|!?\[[^\]]*\]\([^)]*\)|<[^>]+>|(?-i:Tapestry)\w*|%s)"
        r"|(?<![\w-])(?P<term>%s)(?![\w-])" % (ordinary, "|".join(re.escape(a) for a in alternatives)),
        re.IGNORECASE,
    )
    return pattern, by_form


def link_terms(body, pattern, by_form, target, own=()):
    """Link the first use of each term in one line of text.

    `own` lists the terms this line introduces, as (written, heading). Each is
    linked to its own entry where it stands in bold.
    """
    seen = set()
    for written, heading in own:
        bold = "**%s**" % written
        if bold in body:
            body = body.replace(bold, "**[%s](%s#%s)**" % (written, target, slug(heading)), 1)
            seen.add(heading)

    def swap(m):
        if m.group("skip"):
            return m.group(0)
        found = m.group("term")
        key = found[0].lower() + found[1:]
        heading = by_form.get(key) or by_form.get(found.lower())
        if heading is None or heading in seen:
            return found
        seen.add(heading)
        return "[%s](%s#%s)" % (found, target, slug(heading))

    return pattern.sub(swap, body)


def link_cites(body, known, target):
    """Link each line number in brackets to its line."""

    def swap(m):
        def one(n):
            return "[%s](%s#line-%s)" % (n.group(0), target, n.group(0)) if n.group(0) in known else n.group(0)
        return "(" + re.sub(NUM, one, m.group(1)) + ")"

    return CITES.sub(swap, body)


def link_bracket(prefix, known, target):
    """Link the numbers a theorem's bracket rests on."""

    def swap(m):
        def one(n):
            return "[%s](%s#line-%s)" % (n.group(0), target, n.group(0)) if n.group(0) in known else n.group(0)
        return "(" + re.sub(NUM, one, m.group(1)) + ")"

    head, sep, rest = prefix.partition("** ")
    return head + sep + re.sub(r"\(([^)]*)\)", swap, rest)


def build(text):
    terms = read_terms(text)
    pattern, by_form = build_matcher(terms)
    own = {}
    for written, heading, number, _ in terms:
        own.setdefault(number, []).append((written, heading))
    known = set()
    for raw in text:
        m = PREFIX.match(raw)
        if m:
            known.add(m.group(1))

    # The reading copy.
    linked = []
    in_code = False
    in_sources = False
    for i, raw in enumerate(text):
        if raw.startswith("```"):
            in_code = not in_code
            linked.append(raw)
            continue
        if raw.startswith("## "):
            in_sources = raw.startswith("## Documents drawn on")
        if in_code or in_sources or raw.startswith("#") or not raw.strip():
            linked.append(raw)
            if i == 0:
                linked += [
                    "",
                    "> This is the reading copy. Each defined term links to its entry in the "
                    "[glossary](%s), once in each line, and each line number in brackets links to that line. "
                    "The page is generated from [treatise.md](%s) by `scripts/build.py`. To change the text, "
                    "edit treatise.md and run the script." % (GLOSSARY, SOURCE),
                ]
            continue
        m = PREFIX.match(raw)
        prefix, body = (m.group(0), raw[m.end():]) if m else ("", raw)
        mine = own.get(m.group(1), ()) if m else ()
        body = link_cites(link_terms(body, pattern, by_form, GLOSSARY, mine), known, "")
        if m:
            prefix = '<a id="line-%s"></a>%s' % (m.group(1), link_bracket(prefix, known, ""))
        linked.append(prefix + body)

    # The glossary.
    entries = {}
    for written, heading, number, raw in terms:
        entries.setdefault(heading, (number, raw))
    order = sorted(entries, key=lambda h: re.sub(r"[^a-z0-9 ]", "", h.lower()))
    letters = []
    for h in order:
        if h[0].upper() not in letters:
            letters.append(h[0].upper())
    out = [
        "# Glossary",
        "",
        "> The terms of [Tapestry from First Principles](%s), in alphabetical order. Each entry repeats, "
        "word for word, the line of the treatise that introduces the term, and links to that line. "
        "The page is generated from [treatise.md](%s) by `scripts/build.py`. To change an entry, "
        "edit the line in treatise.md and run the script." % (LINKED, SOURCE),
        "",
        "%d terms. " % len(order) + " · ".join("[%s](#%s)" % (c, c.lower()) for c in letters),
    ]
    letter = None
    for h in order:
        if h[0].upper() != letter:
            letter = h[0].upper()
            out += ["", '## <a id="%s"></a>%s' % (letter.lower(), letter)]
        number, raw = entries[h]
        m = PREFIX.match(raw)
        prefix, body = m.group(0), raw[m.end():]
        body = link_cites(link_terms(body, pattern, by_form, "", own[number]), known, LINKED)
        prefix = link_bracket(prefix, known, LINKED)
        out += [
            "",
            '### <a id="%s"></a>%s' % (slug(h), h),
            "",
            prefix + body,
            "",
            "[Line %s in the treatise](%s#line-%s)" % (number, LINKED, number),
        ]
    return "\n".join(out) + "\n", "\n".join(linked) + "\n"


def pages(root=ROOT):
    text = open(os.path.join(root, SOURCE), encoding="utf-8").read().splitlines()
    glossary, linked = build(text)
    return {GLOSSARY: glossary, LINKED: linked}


def stale(root=ROOT):
    """The generated pages that do not match what treatise.md now yields."""
    out = []
    for name, want in pages(root).items():
        path = os.path.join(root, name)
        have = open(path, encoding="utf-8").read() if os.path.exists(path) else None
        if have != want:
            out.append(name)
    return out


def main(argv):
    if "--check" in argv:
        old = stale()
        for name in old:
            print("%s is out of date: run python3 scripts/build.py" % name)
        return 1 if old else 0
    for name, want in pages().items():
        with open(os.path.join(ROOT, name), "w", encoding="utf-8") as f:
            f.write(want)
        print("wrote %s" % name)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
