#!/usr/bin/env python3
"""
Claims check: scans a resume, cover letter or text file for claims you
can't make, using the "Banned patterns" block in your verified-facts.md.

Usage:
    python3 scripts/claims_check.py resume path/to/resume.docx
    python3 scripts/claims_check.py cover-letter path/to/letter.docx
    python3 scripts/claims_check.py text path/to/notes.md
    ... [--facts path/to/verified-facts.md]   (default: ./verified-facts.md)

Reads .docx, .pdf, .md and .txt. Exits with code 1 if any FAIL is found,
so a build script can stop the export.
"""
import os
import re
import sys

DEFAULT_FACTS = "verified-facts.md"


def load_patterns(facts_path):
    """Read the ```claims-patterns block: LEVEL | scope | regex | reason."""
    text = open(facts_path, encoding="utf-8").read()
    m = re.search(r"```claims-patterns\n(.*?)```", text, re.S)
    if not m:
        sys.exit(f"No ```claims-patterns block found in {facts_path}")
    rules = []
    for line in m.group(1).splitlines():
        if not line.strip():
            continue
        parts = line.split(" | ", 3)
        if len(parts) != 4:
            print(f"WARN: skipping malformed pattern line: {line}")
            continue
        level, scope, regex, reason = (p.strip() for p in parts)
        rules.append((level.upper(), scope.lower(), re.compile(regex, re.I), reason))
    approved = re.search(r"\*\*Status:\s*APPROVED", text) is not None
    return rules, approved


def read_lines(path):
    """Return the non-empty lines of a .docx, .pdf, .md or .txt file."""
    ext = os.path.splitext(path)[1].lower()
    if ext == ".docx":
        from docx import Document
        doc = Document(path)
        paras = list(doc.paragraphs)
        for section in doc.sections:
            paras += section.header.paragraphs
        for table in doc.tables:
            for row in table.rows:
                for cell in row.cells:
                    paras += cell.paragraphs
        return [p.text for p in paras if p.text.strip()]
    if ext == ".pdf":
        from pypdf import PdfReader
        text = "\n".join(p.extract_text() or "" for p in PdfReader(path).pages)
        return [l for l in text.splitlines() if l.strip()]
    return [l for l in open(path, encoding="utf-8").read().splitlines() if l.strip()]


def main():
    args = sys.argv[1:]
    facts = DEFAULT_FACTS
    if "--facts" in args:
        i = args.index("--facts")
        facts = args[i + 1]
        del args[i:i + 2]
    if len(args) != 2 or args[0] not in ("resume", "cover-letter", "text"):
        sys.exit(__doc__)
    kind, path = args
    scope_ok = {"all", "resume"} if kind == "resume" else {"all", "letter"}

    rules, approved = load_patterns(facts)
    lines = read_lines(path)
    fails = warns = 0
    print(f"Claims check: {os.path.basename(path)} ({kind}), {len(rules)} rules")
    if not approved:
        print("NOTE: your verified-facts file is still a draft (no **Status: APPROVED** line).")
    for level, scope, rx, reason in rules:
        if scope not in scope_ok:
            continue
        for line in lines:
            m = rx.search(line)
            if not m:
                continue
            start = max(0, m.start() - 50)
            excerpt = line[start:m.end() + 50].strip()
            print(f'{level}: {reason}. Found "{m.group(0)}" in: ...{excerpt}...')
            if level == "FAIL":
                fails += 1
            else:
                warns += 1
    if fails == 0 and warns == 0:
        print("PASS: no banned claims found.")
    else:
        print(f"Result: {fails} FAIL, {warns} WARN")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
