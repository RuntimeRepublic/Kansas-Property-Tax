"""Build the public index from county folders and the statewide calendar."""

import csv
import json
import shutil
from pathlib import Path

import build_assistant

ROOT = Path(__file__).resolve().parents[1]
COUNTIES_ROOT = ROOT / "appeals" / "counties"
INDEX = ROOT / "index"


def last_checked(readme):
    for line in readme.splitlines():
        if line.startswith("Last checked:"):
            return line.split(":", 1)[1].strip()
    return "UNVERIFIED"


def lessons_count(lessons):
    return sum(1 for line in lessons.splitlines() if line.startswith("## Lesson"))


def main():
    state = json.loads((ROOT / "state.json").read_text(encoding="utf-8"))
    with (ROOT / "data" / "counties.csv").open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    if len(rows) != 105:
        raise SystemExit(f"Expected 105 counties, found {len(rows)}")

    records = []
    parts = [
        "For entertainment and educational purposes only. Not legal or tax advice. Information is valid only as of the date it was last checked and is not valid after that date.",
        "",
        "# All county lessons",
        "",
        f"State: {state['state']}. Each section below is one county lessons file.",
        "",
    ]
    for row in sorted(rows, key=lambda item: item["fips"]):
        fips = row["fips"].strip()
        slug = row["slug"].strip()
        name = row["name"].strip()
        folder = COUNTIES_ROOT / f"{fips}-{slug}"
        readme = (folder / "README.md").read_text(encoding="utf-8")
        lessons = (folder / "lessons-learned.md").read_text(encoding="utf-8")
        records.append(
            {
                "fips": fips,
                "name": name,
                "lessons_count": lessons_count(lessons),
                "last_checked": last_checked(readme),
            }
        )
        parts.append(f"## {name} ({fips})")
        parts.append("")
        parts.append(lessons.strip())
        parts.append("")

    INDEX.mkdir(exist_ok=True)
    (INDEX / "counties.json").write_text(
        json.dumps(records, indent=2) + "\n",
        encoding="utf-8",
        newline="\n",
    )
    (INDEX / "lessons-all.md").write_text(
        "\n".join(parts).rstrip() + "\n",
        encoding="utf-8",
        newline="\n",
    )
    shutil.copyfile(
        ROOT / "appeals" / "statewide" / "calendar.md",
        INDEX / "calendar.md",
    )
    print(f"Indexed {len(records)} counties.")
    build_assistant.main()


if __name__ == "__main__":
    main()
