For entertainment and educational purposes only. Not legal or tax advice. Information is valid only as of the date it was last checked and is not valid after that date.

# Contributing

A lesson gets into a county file in one of two ways.

1. The after-action report form.
2. A reviewed pull request.

The form: https://github.com/RuntimeRepublic/Kansas-Property-Tax/issues/new?template=appeal-report.yml

The form asks for county FIPS, tax year, route, level reached, outcome bucket, what worked, what didn't, and one tip. It asks you not to enter an address, a parcel number, dollar amounts, or a name.

A pull request that adds a lesson uses the same facts, in that county's `lessons-learned.md`, under a heading that starts with `## Lesson`. The heading `## Report format` is the blank form, not a lesson. [DATA-RULES.md](DATA-RULES.md) is the privacy rule. Call signs only.

Do not open a blank issue. Blank issues are off. Join forms for level 2 and level 3 are in [LEVELS.md](LEVELS.md).

County folders are created by `scripts/make_counties.py`. Do not overwrite a county folder that already has local notes. The index is built by `scripts/build_index.py`.
