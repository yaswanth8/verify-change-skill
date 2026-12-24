#!/usr/bin/env python3
"""notes: keep short notes in a JSON file."""
import argparse
import json
import os

PATH = os.environ.get("NOTES_FILE", "notes.json")


def load():
    if not os.path.exists(PATH):
        return []
    with open(PATH) as f:
        return json.load(f)


def save(notes):
    with open(PATH, "w") as f:
        json.dump(notes, f)


def main(argv=None):
    p = argparse.ArgumentParser(prog="notes")
    sub = p.add_subparsers(dest="cmd", required=True)
    add = sub.add_parser("add")
    add.add_argument("text")
    add.add_argument("--tag", default="")
    ls = sub.add_parser("list")
    ls.add_argument("--tag")
    ls.add_argument("--last", type=int, help="show only the last N notes")
    a = p.parse_args(argv)
    notes = load()
    if a.cmd == "add":
        notes.append({"text": a.text, "tag": a.tag})
        save(notes)
        print(f"added note {len(notes)}")
    else:
        if a.tag:
            notes = [n for n in notes if n["tag"] == a.tag]
        if a.last is not None:
            notes = notes[-a.last:]
        for i, n in enumerate(notes, 1):
            print(f"{i}. {n['text']}")


if __name__ == "__main__":
    main()
