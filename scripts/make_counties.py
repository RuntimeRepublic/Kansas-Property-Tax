"""Create county folders from the template. Never overwrite an existing folder."""

import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TEMPLATE = ROOT / "appeals" / "counties" / "_template"
DEST_ROOT = ROOT / "appeals" / "counties"
TEMPLATE_FILES = ("README.md", "lessons-learned.md")


def load_state():
    state = json.loads((ROOT / "state.json").read_text(encoding="utf-8"))
    for key in ("state", "code", "tax_appeal_board", "board_url", "hub_repo"):
        if not state.get(key):
            raise SystemExit(f"state.json is missing {key}")
    return state


def load_counties():
    with (ROOT / "data" / "counties.csv").open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    if len(rows) != 105:
        raise SystemExit(f"Expected 105 counties, found {len(rows)}")
    return rows


def fill(text, state, row):
    replacements = {
        "{{COUNTY_NAME}}": row["name"].strip(),
        "{{FIPS}}": row["fips"].strip(),
        "{{SLUG}}": row["slug"].strip(),
        "{{STATE}}": state["state"],
        "{{STATE_CODE}}": state["code"],
        "{{BOARD_NAME}}": state["tax_appeal_board"],
        "{{BOARD_URL}}": state["board_url"],
        "{{HUB_REPO}}": state["hub_repo"],
    }
    for key, value in replacements.items():
        text = text.replace(key, value)
    if "{{" in text:
        raise SystemExit(f"Unfilled placeholder for {row['fips']}")
    return text


def main():
    state = load_state()
    rows = load_counties()
    created = 0
    skipped = 0
    for row in rows:
        fips = row["fips"].strip()
        slug = row["slug"].strip()
        if len(fips) != 5 or not fips.isdigit():
            raise SystemExit(f"Bad FIPS: {fips}")
        dest = DEST_ROOT / f"{fips}-{slug}"
        if dest.exists():
            skipped += 1
            continue
        dest.mkdir(parents=True)
        for name in TEMPLATE_FILES:
            source = TEMPLATE / name
            text = fill(source.read_text(encoding="utf-8"), state, row)
            (dest / name).write_text(text, encoding="utf-8", newline="\n")
        created += 1
    print(f"Created {created} county folders. Skipped {skipped} existing folders.")


if __name__ == "__main__":
    main()
