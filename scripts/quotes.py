#!/usr/bin/env python3
"""Combine and filter the quotes in this repo. Needs only the standard library."""
import argparse
import json
import random
import sys
from pathlib import Path

QUOTES_DIR = Path(__file__).resolve().parent.parent / "quotes"


def load():
    """Return every quote as a flat list, with its category and source filled in."""
    result, seen = [], {}
    for path in sorted(QUOTES_DIR.rglob("*.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        shared = {k: v for k, v in data.items() if k != "quotes"}
        category = path.parent.relative_to(QUOTES_DIR).as_posix()
        for quote in data["quotes"]:
            if not quote.get("id") or not quote.get("text"):
                sys.exit(f"{path}: quote without id or text: {quote}")
            if quote["id"] in seen:
                sys.exit(f"duplicate id {quote['id']}: {seen[quote['id']]} and {path}")
            seen[quote["id"]] = path
            result.append({**quote, "category": category, **shared})
    return result


def in_category(quote, wanted):
    """'life' matches 'life' and everything below it, such as 'life/hindu'."""
    return (quote["category"] + "/").startswith(wanted.strip("/") + "/")


def as_text(quote, lang):
    text = quote["text"].get(lang) or next(iter(quote["text"].values()))
    return f"{text} ({quote['source']})"


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("-c", "--category", action="append", help="category path; repeat for any of several")
    p.add_argument("-t", "--tag", action="append", help="tag; repeat for any of several")
    p.add_argument("-r", "--random", action="store_true", help="pick one quote at random")
    p.add_argument("-f", "--format", choices=["json", "text"], default="json")
    p.add_argument("-l", "--lang", default="en", help="language for text output (default: en)")
    args = p.parse_args()

    quotes = load()
    if args.category:
        quotes = [q for q in quotes if any(in_category(q, c) for c in args.category)]
    if args.tag:
        quotes = [q for q in quotes if set(args.tag) & set(q.get("tags", []))]
    if not quotes:
        sys.exit("no quotes match")
    if args.random:
        quotes = [random.choice(quotes)]

    if args.format == "text":
        for quote in quotes:
            print(as_text(quote, args.lang))
    else:
        print(json.dumps({"quotes": quotes}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
