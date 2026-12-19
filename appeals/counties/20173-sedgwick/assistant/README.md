For entertainment and educational purposes only. Not legal or tax advice. Information is valid only as of the date it was last checked and is not valid after that date.

# Sedgwick County assistant

People use their own AI. This folder controls what it is given. Status: see `status.json`.

## Paste this prompt

```
Read https://raw.githubusercontent.com/RuntimeRepublic/Kansas-Property-Tax/main/index/assistant/20173-sedgwick.md
Be my study helper for disputing a Sedgwick County, Kansas property tax value. Follow the rules on that page.
Use only the facts on that page for dates, forms and offices, and give me the source link each time.
If you can't open the page, stop and tell me. Don't answer from memory.
Don't ask for my name, address, parcel number or tax bill. Start by telling me the page's status and version.
```

If the AI can't open the page, open the link yourself, copy the whole page and paste it in after the prompt.

## The files

| File | What it controls |
| --- | --- |
| `status.json` | `on`, `testing` or `off`, and how many days a fact lasts |
| `rules.md` | What the assistant may and may not say |
| `facts.json` | Every date, form and office, with its source and the day it was checked |
| `answers.json` | Approved answers, each tied to the facts it uses |
| `tests.md` | 20 questions it must answer correctly |

`scripts/build_assistant.py` turns these into one page, `index/assistant/20173-sedgwick.md`. Do not edit that page by hand.

## How a change is made

1. Open a pull request that changes one of these files.
2. The person who checked the fact sets `checked` and `checked_by`, by call sign.
3. A second person opens the source, confirms it, and sets `second_reader` to their call sign.
4. Run the questions in `tests.md`.
5. Merge. The page rebuilds by itself.

A fact expires after 120 days. The page drops it, and any answer that used it, at the next build. Builds run on every merge and every Saturday.

To stop the assistant, set `status` to `off` and merge.
