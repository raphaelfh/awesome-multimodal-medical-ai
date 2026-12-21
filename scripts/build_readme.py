#!/usr/bin/env python3
"""Build the README dataset tables from data/datasets.csv.

python3 scripts/build_readme.py          rewrite the tables in README.md
python3 scripts/build_readme.py --check  validate the CSV and fail if README.md is out of date

Standard library only.
"""
import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CSV_PATH = ROOT / "data" / "datasets.csv"
README = ROOT / "README.md"

FIELDS = [
    "name", "open_access", "access_level", "access_note", "section", "condition",
    "modalities", "subjects", "scale_note", "license", "host", "summary",
    "url", "doi", "last_verified",
]
REQUIRED = [
    "name", "open_access", "access_level", "section", "condition",
    "modalities", "subjects", "summary", "url",
]
LEVELS = {
    "open": "🟢 Open",
    "registration": "🟡 Registration",
    "application": "🔴 Application",
}
OPEN_VALUES = {"yes", "partial", "no"}
MAX_TAGS = 6
HEADER = (
    "| Dataset | Condition | Modalities | Subjects | License | Open or closed |\n"
    "| :-- | :-- | :-- | :-- | :-- | :-- |"
)
BLOCK = re.compile(r"(<!-- BEGIN TABLE: (.+?) -->\n).*?(<!-- END TABLE -->)", re.S)


def load():
    with CSV_PATH.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != FIELDS:
            sys.exit(f"datasets.csv: columns must be exactly {', '.join(FIELDS)}")
        return list(reader)


def tags(row):
    return [t.strip() for t in row["modalities"].split(";") if t.strip()]


def validate(rows, sections):
    errors, seen = [], set()
    for i, r in enumerate(rows, start=2):
        where = f"line {i} ({r['name']})"
        errors += [f"{where}: {f} is empty" for f in REQUIRED if not r[f].strip()]
        if r["access_level"] not in LEVELS:
            errors.append(f"{where}: access_level must be one of {', '.join(LEVELS)}")
        if r["open_access"] not in OPEN_VALUES:
            errors.append(f"{where}: open_access must be yes, partial or no")
        if (r["open_access"] == "no") == (r["access_level"] == "open"):
            errors.append(f"{where}: open_access and access_level disagree")
        if r["section"] not in sections:
            errors.append(f"{where}: README has no table for section '{r['section']}'")
        if len(tags(r)) > MAX_TAGS:
            errors.append(f"{where}: more than {MAX_TAGS} modality tags")
        if any("|" in v for v in r.values()):
            errors.append(f"{where}: '|' would break the README table")
        if re.search(r"[()\s]", r["url"]) or not r["url"].startswith("https://"):
            errors.append(f"{where}: url must be https with parentheses percent-encoded")
        for key in (r["name"].lower(), r["url"].rstrip("/").lower()):
            if key in seen:
                errors.append(f"{where}: duplicate {key}")
            seen.add(key)
    return errors


def with_note(text, note):
    return f"{text}<br><sub>{note}</sub>" if note else text


def render(rows):
    lines = [HEADER]
    for r in sorted(rows, key=lambda r: r["name"].lower()):
        cells = [
            f"**[{r['name']}]({r['url']})**<br><sub>{r['summary']}</sub>",
            r["condition"],
            " ".join(f"`{t}`" for t in tags(r)),
            with_note(r["subjects"], r["scale_note"]),
            r["license"] or "—",
            with_note(LEVELS[r["access_level"]], r["access_note"]),
        ]
        lines.append("| " + " | ".join(cells) + " |")
    return "\n".join(lines) + "\n"


def main():
    rows = load()
    old = README.read_text(encoding="utf-8")
    sections = [m.group(2) for m in BLOCK.finditer(old)]
    errors = validate(rows, sections)
    errors += [f"section '{s}' has no rows" for s in sections
               if not any(r["section"] == s for r in rows)]
    if errors:
        sys.exit("\n".join(errors))
    new = BLOCK.sub(
        lambda m: m[1] + render([r for r in rows if r["section"] == m[2]]) + m[3], old
    )
    if "--check" in sys.argv[1:]:
        if new != old:
            sys.exit("README.md is out of date: run python3 scripts/build_readme.py")
        print(f"OK: {len(rows)} entries, README.md in sync")
        return
    README.write_text(new, encoding="utf-8")
    print(f"README.md written from {len(rows)} entries")


if __name__ == "__main__":
    main()
