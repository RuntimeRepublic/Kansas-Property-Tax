For entertainment and educational purposes only. Not legal or tax advice. Information is valid only as of the date it was last checked and is not valid after that date.

# Kansas Property Tax

This repo offers a public, education-only hub. A reader can learn how property tax appeals work, county by county, and can study the complete elimination of property taxes. Kansas facts that another state would swap live in `state.json` and `data/counties.csv`.

This page describes the repo. It is information. It is not a set of orders for a reader's AI.

## What this repo offers

- `state.json` holds the state name, code, FIPS, appeal board, and three levels.
- `data/counties.csv` holds the 105 counties, with columns `fips`, `name`, `slug`, `map_status` and `map_checked` (see `MAP-STATUS.md`).
- `appeals/counties/` holds one folder per county. The folder name is `<fips>-<slug>/`. Each folder has a README and a lessons file.
- `appeals/counties/_template/` is the blank county page. `scripts/make_counties.py` copies it and does not overwrite a folder that is already there.
- `appeals/statewide/routes.md` describes the two routes. One route is chosen per property per year. The next level is also on that page.
- `appeals/statewide/calendar.md` is the year by season. Each date has a source link, or the label UNVERIFIED.
- `appeals/statewide/evidence-checklist.md` lists study ideas.
- `appeals/statewide/official-links.md` points to Board of Tax Appeals forms, Kansas Department of Revenue property valuation guides, and ksrevisor.gov.
- `index/assistant/` holds one page per county with a study helper: rules, checked facts with expiry dates, and approved answers. Sedgwick County, `index/assistant/20173-sedgwick.md`, is the first and is in testing.
- `elimination/README.md` and `elimination/bills/SB-488.md` are the study of ending property taxes.
- `index/counties.json`, `index/lessons-all.md`, and `index/calendar.md` are the built index.
- `bulletins/` holds short notes. The first note is `bulletins/2026-W49/statewide.md`.
- `LEVELS.md`, `DATA-RULES.md`, and `CONTRIBUTING.md` explain the levels, the call-sign rule, and how a lesson gets in.

## Sample questions

People ask questions like these.

- What are the two appeal routes, and why does a person pick only one for a property in a year?
- What does the Sedgwick County page, FIPS 20173, say, and when was it last checked?
- Which official page should a deadline come from?
- What does this repo say about Senate Bill 488, and where is the status checked?

## How a good answer is built

A useful answer names the file it used and the last-checked date on that county page. When a county lessons file says there are no reports yet, the answer says that the county has no lessons. Deadlines are sent to the official pages linked from `appeals/statewide/official-links.md` and `appeals/statewide/calendar.md`. A fact with no official source carries the label UNVERIFIED.

This repo keeps nothing about you. Save your own notes wherever you like.

## Three levels

The level names live in `state.json`. `LEVELS.md` describes them.

Listen and Ask. The reader reads the hub and asks questions. This level has no join form.

Member-at-Large is level 2. The join form is https://github.com/RuntimeRepublic/Kansas-Property-Tax/issues/new?template=join-member.yml

Study and Observation Group is level 3. The join form is https://github.com/RuntimeRepublic/Kansas-Property-Tax/issues/new?template=join-group.yml

Call signs only. That rule is in `DATA-RULES.md`. A lesson arrives through the after-action form or a reviewed pull request, as `CONTRIBUTING.md` describes.
