#!/usr/bin/env python3
"""Write words.json: ALife's earned-word list, generated from ALife's own sources.

Sources (nothing is typed in by hand here; every value is parsed out of these files):

  WORD_SCHEMA.md               the "Current roster" table  -> word, tier, feeds, one-line
  CONSTELLA_TO_EXPERIMENTS.md  the "- **word:** ..." entries -> claim, receipt (the check)
  alife-core/tests/golden.rs   the determinism anchor every `alife-core` receipt rests on

Each word carries where it is defined (file + line) and the command that checks it. A word
whose sources give no schema-form receipt gets `"check": null` -- that is reported, never
invented.

Usage:
  python scripts/export_words.py           rewrite words.json
  python scripts/export_words.py --check   exit 1 if words.json is not current
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ROSTER_FILE = "WORD_SCHEMA.md"
LEDGER_FILE = "CONSTELLA_TO_EXPERIMENTS.md"
GOLDEN_TEST = "alife-core/tests/golden.rs"
OUTPUT_FILE = "words.json"

# Longest first, so "confirmed-boundary" is not read as "confirmed".
TIERS = (
    "confirmed-boundary",
    "confirmed-negative",
    "confirmed",
    "asserted",
    "candidate",
    "refuted",
    "speculative",
)


class SourceError(Exception):
    """A source file no longer has the shape this script parses."""


def _lines(name: str) -> list[str]:
    return (ROOT / name).read_text(encoding="utf-8").splitlines()


def _slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def _tier(raw: str) -> str:
    low = raw.lower()
    for tier in TIERS:
        if low.startswith(tier):
            return tier
    raise SourceError(f"{ROSTER_FILE}: unknown tier {raw!r}")


def _unwrap(cell: str) -> str | None:
    text = cell.strip().replace("`", "").replace("**", "").strip()
    return None if text in ("", "—", "-") else text


def _split_words(cell: str) -> list[str]:
    """One roster cell can name several words: `a`; `b`  or  a, b, c."""
    parts = [p.strip() for p in cell.split(";") if p.strip()]
    if len(parts) == 1 and "`" not in cell:
        bits = [b.strip() for b in cell.split(",")]
        if len(bits) > 1 and all(re.fullmatch(r"[a-z0-9-]+", b) for b in bits):
            parts = bits
    return parts


def parse_roster() -> list[dict]:
    """Words from the roster table in WORD_SCHEMA.md, in table order."""
    lines = _lines(ROSTER_FILE)
    try:
        start = next(i for i, l in enumerate(lines) if l.startswith("## Current roster"))
    except StopIteration:
        raise SourceError(f"{ROSTER_FILE}: no '## Current roster' heading") from None

    words: list[dict] = []
    in_table = False
    for idx in range(start + 1, len(lines)):
        line = lines[idx]
        if not line.startswith("|"):
            if in_table:
                break
            continue
        in_table = True
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) != 4:
            raise SourceError(f"{ROSTER_FILE}:{idx + 1}: expected 4 cells, got {len(cells)}")
        if cells[0] == "word" or set(cells[0]) <= set("-: "):
            continue  # header / separator
        word_cell, tier_raw, feeds, one_line = cells
        where = {"file": ROSTER_FILE, "line": idx + 1}

        if word_cell.startswith("—"):  # "— its boundary": belongs to the row above
            if not words:
                raise SourceError(f"{ROSTER_FILE}:{idx + 1}: boundary row with no word above")
            words[-1]["boundary"] = {
                "tier": _tier(tier_raw),
                "tier_raw": tier_raw,
                "one_line": one_line,
                "definition": where,
            }
            continue

        for part in _split_words(word_cell):
            label = part.replace("`", "").strip().strip('"').strip()
            word = _slug(label.split("→")[0])
            if not word:
                raise SourceError(f"{ROSTER_FILE}:{idx + 1}: cannot read a word from {part!r}")
            words.append(
                {
                    "word": word,
                    "label": label,
                    "tier": _tier(tier_raw),
                    "tier_raw": tier_raw,
                    "one_line": one_line,
                    "feeds": _unwrap(feeds),
                    "definition": dict(where),
                    "boundary": None,
                    "entry": None,
                    "claim": None,
                    "check": None,
                }
            )

    if not words:
        raise SourceError(f"{ROSTER_FILE}: roster table is empty")
    seen: set[str] = set()
    for w in words:
        if w["word"] in seen:
            raise SourceError(f"{ROSTER_FILE}: word {w['word']!r} appears twice in the roster")
        seen.add(w["word"])
    return words


_WORD_RE = re.compile(r"^  - \*\*word:\*\* `([^`]+)`")
_FIELD_RE = re.compile(r"^  - \*\*([a-z][a-z -]*?)(?: \([^)]*\))?:\*\*\s*(.*)$")


def parse_ledger() -> dict[str, dict]:
    """Schema-form entries (`- **word:** ...`) from CONSTELLA_TO_EXPERIMENTS.md."""
    lines = _lines(LEDGER_FILE)
    entries: dict[str, dict] = {}
    current: dict | None = None
    field: str | None = None

    for idx, line in enumerate(lines):
        m = _WORD_RE.match(line)
        if m:
            word = _slug(m.group(1))
            if word in entries:
                raise SourceError(f"{LEDGER_FILE}:{idx + 1}: second entry for {word!r}")
            current = {"line": idx + 1, "fields": {}, "field_lines": {}}
            entries[word] = current
            field = None
            continue
        if current is None:
            continue
        m = _FIELD_RE.match(line)
        if m:
            field = m.group(1).strip()
            current["fields"][field] = m.group(2).strip()
            current["field_lines"][field] = idx + 1
        elif field and line.startswith("    ") and line.strip():
            current["fields"][field] += " " + line.strip()  # wrapped continuation
        else:
            field = None  # prose between entries; the entry stays open for later fields
            if not line.startswith("  "):
                current = None  # left the indented block
    return entries


def _check(entry: dict) -> dict | None:
    receipt = entry["fields"].get("receipt")
    if receipt is None:
        return None
    line = entry["field_lines"]["receipt"]
    m = re.search(r"`(alife-core\s+(\S+)[^`]*)`", receipt)
    if not m:
        raise SourceError(f"{LEDGER_FILE}:{line}: receipt has no `alife-core ...` command")
    return {
        "kind": "command",
        "command": m.group(1),
        "subcommand": m.group(2),
        "receipt": receipt,
        "source": {"file": LEDGER_FILE, "line": line},
    }


def build() -> dict:
    words = parse_roster()
    ledger = parse_ledger()
    by_word = {w["word"]: w for w in words}

    unknown = sorted(set(ledger) - set(by_word))
    if unknown:
        raise SourceError(
            f"{LEDGER_FILE} has schema entries missing from the {ROSTER_FILE} roster: {unknown}"
        )
    for name, entry in ledger.items():
        w = by_word[name]
        w["entry"] = {"file": LEDGER_FILE, "line": entry["line"]}
        w["claim"] = entry["fields"].get("claim")
        w["check"] = _check(entry)

    if not (ROOT / GOLDEN_TEST).is_file():
        raise SourceError(f"{GOLDEN_TEST} is missing: the receipts have no determinism anchor")

    return {
        "schema_version": 1,
        "generated_by": "scripts/export_words.py",
        "note": "Generated file. Do not edit; run `python scripts/export_words.py`.",
        "sources": [ROSTER_FILE, LEDGER_FILE],
        "determinism_anchor": {
            "kind": "test",
            "test": GOLDEN_TEST,
            "command": "cargo test --release",
            "cwd": "alife-core",
        },
        "counts": {
            "words": len(words),
            "with_check": sum(1 for w in words if w["check"]),
            "without_check": sum(1 for w in words if not w["check"]),
        },
        "words": words,
    }


def render() -> str:
    return json.dumps(build(), indent=2, ensure_ascii=False) + "\n"


def read_output() -> str | None:
    path = ROOT / OUTPUT_FILE
    if not path.is_file():
        return None
    # Line endings are a checkout setting (.gitattributes text=auto), not content.
    return path.read_bytes().decode("utf-8").replace("\r\n", "\n")


def main(argv: list[str]) -> int:
    try:
        text = render()
    except SourceError as err:
        print(f"export_words: {err}", file=sys.stderr)
        return 2
    if "--check" in argv:
        if read_output() == text:
            print(f"{OUTPUT_FILE} is current")
            return 0
        print(
            f"{OUTPUT_FILE} is stale: run `python scripts/export_words.py` and commit it",
            file=sys.stderr,
        )
        return 1
    with open(ROOT / OUTPUT_FILE, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    data = json.loads(text)
    print(f"wrote {OUTPUT_FILE}: {data['counts']}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
