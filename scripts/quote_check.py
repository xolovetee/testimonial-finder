#!/usr/bin/env python3
"""Make sure every quote is really in the transcripts, word for word.

  quote_check.py QUOTES.md TRANSCRIPTS_FOLDER

Reads every quote in QUOTES.md: the text between " marks on a line that starts with >
Plain Python 3.9+, nothing to install, nothing leaves the computer.
"""
import html
import re
import sys
from pathlib import Path

TYPES = {".txt", ".md", ".vtt", ".srt", ".json"}


def plain(text):
    text = html.unescape(text)
    text = re.sub(r"(?m)^\s*(?:\d+\s*$|.*-->.*$|WEBVTT.*$)", " ", text)             # subtitle numbers and times
    text = re.sub(r"[\[(]?\b\d{1,2}:\d{2}(?::\d{2})?(?:[.,]\d{1,3})?\b[\])]?", " ", text)
    text = re.sub(r"<[^>\n]+>", " ", text).lower().replace("’", "'").replace("\\n", " ")
    return " ".join(re.findall(r"[^\W_]+(?:'[^\W_]+)?", text))


def in_order(parts, book):
    """every piece around a "..." is there, in the order it was said"""
    at = 0
    for x in filter(None, parts):
        at = book.find(f" {x} ", at)
        if at < 0:
            return False
        at += len(x) + 1
    return any(parts)


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    books = {p.name: " " + plain(p.read_text(encoding="utf-8-sig", errors="replace")) + " "
             for p in sorted(Path(sys.argv[2]).expanduser().rglob("*")) if p.suffix.lower() in TYPES
             and p.resolve() != Path(sys.argv[1]).expanduser().resolve()}
    text = Path(sys.argv[1]).expanduser().read_text(encoding="utf-8-sig").replace("“", '"').replace("”", '"')
    quotes = re.findall(r'(?m)^>\s*"(.+)"', text)
    if not books or not quotes:
        sys.exit(f"STOPPED: I found {len(quotes)} quotes and {len(books)} transcripts.")
    bad = 0
    for q in quotes:
        parts = [plain(x) for x in re.split(r"\s*(?:\.\.\.|…)\s*", q)]
        where = [n for n, b in books.items() if in_order(parts, b)]
        bad += not where
        print(f"{'EXACT' if where else 'CHANGED OR MISSING'}  \"{q[:70]}\"{'  in ' + where[0] if where else ''}")
    print(f"\n{len(quotes)} quotes, {bad} to fix. This checks the words, not who said them.")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
