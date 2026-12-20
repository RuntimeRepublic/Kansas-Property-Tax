"""Build one self-contained assistant page per county from its assistant/ folder.

Facts past their expiry are dropped, along with any answer that uses them.
"""

import json
import os
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
COUNTIES = ROOT / "appeals" / "counties"
OUT = ROOT / "index" / "assistant"
DISCLAIMER = (
    "For entertainment and educational purposes only. Not legal or tax advice. "
    "Information is valid only as of the date it was last checked and is not valid after that date."
)


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def build(folder, today):
    title = (folder.parent / "README.md").read_text(encoding="utf-8")
    name = next(l[2:].strip() for l in title.splitlines() if l.startswith("# "))
    status = load(folder / "status.json")
    if status["status"] not in ("on", "testing", "off"):
        raise SystemExit(f"{folder}: bad status {status['status']}")
    out = [DISCLAIMER, "", f"# {name} property tax study helper", "",
           f"Status: {status['status']}. Version: {status['version']}."]
    if status["status"] == "off":
        out += ["", "This helper is turned off. It has no current answers.",
                "Official pages: https://bota.kansas.gov/ and the county treasurer."]
        return "\n".join(out) + "\n"
    if status["status"] == "testing":
        out += ["", "This helper is being tested. Confirm everything with the county treasurer."]

    good, expired, ids = {}, [], set()
    for fact in load(folder / "facts.json"):
        if fact["id"] in ids:
            raise SystemExit(f"{folder}: duplicate fact {fact['id']}")
        ids.add(fact["id"])
        if not fact["source"].startswith("https://"):
            raise SystemExit(f"{folder}: {fact['id']} has no source link")
        checked = date.fromisoformat(fact["checked"])
        fact["through"] = checked + timedelta(days=status["expires_after_days"])
        if today <= fact["through"]:
            good[fact["id"]] = fact
        else:
            expired.append(fact)

    out += ["", "## Rules for this helper", "", (folder / "rules.md").read_text(encoding="utf-8").strip()]
    out += ["", "## Checked facts", ""]
    for fact in good.values():
        second = fact["second_reader"] or "not yet"
        out += [f"- **{fact['id']}**: {fact['fact']}",
                f"  Source: {fact['source']} | Checked {fact['checked']} | "
                f"Good through {fact['through']} | Second reader: {second}"]
    out += ["", "## Approved answers", ""]
    for item in load(folder / "answers.json"):
        missing = set(item["uses"]) - ids
        if missing:
            raise SystemExit(f"{folder}: answer uses unknown facts {sorted(missing)}")
        if all(i in good for i in item["uses"]):
            out += [f"**{item['question']}** {item['answer']} (Facts: {', '.join(item['uses'])})", ""]
    if expired:
        out += ["## Expired: no current answer", ""]
        out += [f"- {f['id']}: see {f['source']}" for f in expired]
    return "\n".join(out).rstrip() + "\n"


def main():
    override = os.environ.get("ASSISTANT_TODAY")
    today = date.fromisoformat(override) if override else date.today()
    OUT.mkdir(parents=True, exist_ok=True)
    folders = sorted(p for p in COUNTIES.glob("*/assistant") if p.is_dir())
    for folder in folders:
        page = build(folder, today)
        (OUT / f"{folder.parent.name}.md").write_text(page, encoding="utf-8", newline="\n")
    print(f"Built {len(folders)} assistant page(s).")


if __name__ == "__main__":
    main()
