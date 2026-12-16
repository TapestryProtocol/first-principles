#!/usr/bin/env python3
"""Check treatise.md against its own rules.

Errors (exit 1):
  - a numbered line with an unknown label, or a number used twice
  - numbered lines out of order
  - a line number cited anywhere that no line carries
  - a theorem whose bracket cites a line that comes after it
  - section 10's counts of primitives, axioms and requirements not matching the lines

  - glossary.md or treatise-linked.md out of date (they are built by scripts/build.py)

Warnings (exit 0):
  - a line whose text points forward to a later line or section

Run: python3 scripts/check.py [path/to/treatise.md]
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LABELS = ("Primitive", "Definition", "Axiom", "Requirement", "Theorem", "Observation", "Convention")
NUM = r"\d+(?:\.\d+)?"
LINE = re.compile(r"^\*\*(%s)\*\* \*(\w+)(?: \(([^)]*)\))?\.\*\s*(.*)$" % NUM)
THESIS = re.compile(r"^\*\*(\d+)\*\* (?!\*)(.*)$")
PAREN = re.compile(r"\(((?:%s)(?:, (?:%s))*)\)" % (NUM, NUM))
RANGE = re.compile(r"\((%s) to (%s)\)" % (NUM, NUM))
SECTION = re.compile(r"[Ss]ections? (\d+)(?: to (\d+))?")
WORDS = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7,
         "eight": 8, "nine": 9, "ten": 10, "eleven": 11, "twelve": 12}


def key(n):
    """Tractatus order: 3 < 3.001 < 3.01 < 3.1 < 3.11 < 3.2."""
    whole, _, frac = n.partition(".")
    return (int(whole), frac)


def main(path):
    text = open(path, encoding="utf-8").read().splitlines()
    errors, warnings = [], []
    lines = []      # (number, label, bracket cites, body, file line)
    theses = set()
    for i, raw in enumerate(text, 1):
        m = LINE.match(raw)
        if m:
            n, label, cites, body = m.groups()
            if label not in LABELS:
                errors.append("%s (file line %d): unknown label %r" % (n, i, label))
            cited = [c.strip() for c in cites.split(",")] if cites else []
            lines.append((n, label, cited, body, i))
            continue
        m = THESIS.match(raw)
        if m:
            theses.add(m.group(1))

    numbers = [l[0] for l in lines]
    seen = set()
    for n in numbers:
        if n in seen:
            errors.append("%s: number used twice" % n)
        seen.add(n)
    if theses & seen:
        errors.append("thesis and labelled line share a number: %s" % ", ".join(sorted(theses & seen)))
    for a, b in zip(numbers, numbers[1:]):
        if key(a) >= key(b):
            errors.append("%s comes before %s: out of order" % (a, b))

    known = seen | theses
    for n, label, cited, body, i in lines:
        for c in cited:
            if c not in known:
                errors.append("%s cites %s, which no line carries" % (n, c))
            elif key(c) >= key(n):
                errors.append("%s rests on %s, which comes after it" % (n, c))
        forward = set()
        for group in PAREN.findall(body):
            for c in group.split(", "):
                if c not in known:
                    errors.append("%s mentions (%s), which no line carries" % (n, c))
                elif key(c) > key(n):
                    forward.add(c)
        for a, b in RANGE.findall(body):
            for c in (a, b):
                if c not in known:
                    errors.append("%s mentions (%s), which no line carries" % (n, c))
        for a, b in SECTION.findall(body):
            # "Sections 3 to 8", said inside section 3, states a scope and points nowhere.
            if int(a) > key(n)[0]:
                forward.add("section %s" % (a if not b else a + " to " + b))
        if forward:
            warnings.append("%s points forward to %s" % (n, ", ".join(sorted(forward, key=str))))

    # Numbers mentioned outside the numbered lines (tables, lists, captions) must exist too.
    for i, raw in enumerate(text, 1):
        if LINE.match(raw) or THESIS.match(raw):
            continue
        for group in PAREN.findall(raw):
            for c in group.split(", "):
                if c not in known:
                    errors.append("file line %d mentions (%s), which no line carries" % (i, c))
        if raw.startswith("|"):
            for cell in raw.split("|"):
                cell = cell.strip()
                if re.fullmatch(r"(?:%s)(?:, (?:%s))*" % (NUM, NUM), cell):
                    for c in cell.split(", "):
                        if c not in known and "." in c:
                            errors.append("file line %d lists %s, which no line carries" % (i, c))

    counts = {l: sum(1 for x in lines if x[1] == l) for l in LABELS}
    joined = " ".join(text)
    m = re.search(r"rests on (\w+) primitives and (\w+) axioms.*?fulfils (\w+) requirements", joined)
    if m:
        def num(w):
            return int(w) if w.isdigit() else WORDS.get(w.lower(), -1)
        for word, label in zip(m.groups(), ("Primitive", "Axiom", "Requirement")):
            if num(word) != counts[label]:
                errors.append("section 10 says %s %ss; the lines have %d" % (word, label.lower(), counts[label]))
    else:
        warnings.append("could not find section 10's count of primitives, axioms and requirements")

    if os.path.abspath(path) == os.path.join(ROOT, "treatise.md"):
        sys.path.insert(0, os.path.join(ROOT, "scripts"))
        import build
        for name in build.stale(ROOT):
            errors.append("%s is out of date: run python3 scripts/build.py" % name)

    print("%d numbered lines: %s" % (len(lines), ", ".join("%d %s" % (counts[l], l.lower()) for l in LABELS)))
    if theses:
        print("%d theses: %s" % (len(theses), ", ".join(sorted(theses, key=int))))
    for w in warnings:
        print("warning: " + w)
    for e in errors:
        print("ERROR: " + e)
    print("%d errors, %d warnings" % (len(errors), len(warnings)))
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "treatise.md"))
