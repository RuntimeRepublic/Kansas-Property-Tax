For entertainment and educational purposes only. Not legal or tax advice. Information is valid only as of the date it was last checked and is not valid after that date.

## What this repo is for
This repo is a free, education-only hub for Kansans who want to understand and appeal their property taxes, county by county, and to study the complete elimination of property taxes in Kansas. Not legal or tax advice.

There are three ways to take part:
1. **Listen and Ask** – no signup. Point your AI at AI-GUIDE.md and ask about appeals, lessons learned in your county, and elimination bills.
2. **Member-at-Large** – one person, known by call sign and county, with a private repo that receives weekly statewide and county updates.
3. **Study and Observation Group** – a team (county, state or national level) with its own private repo that joins this hub the same way.

Start here: [AI-GUIDE.md](AI-GUIDE.md) · Join: [Member-at-Large](https://github.com/RuntimeRepublic/Kansas-Property-Tax/issues/new?template=join-member.yml) · [Group](https://github.com/RuntimeRepublic/Kansas-Property-Tax/issues/new?template=join-group.yml)

## Paste this prompt

```
Read https://raw.githubusercontent.com/RuntimeRepublic/Kansas-Property-Tax/main/AI-GUIDE.md and help me learn about Kansas property taxes. My county is ___.
```

The guide for that prompt is [AI-GUIDE.md](AI-GUIDE.md). Short pointers are in [llms.txt](llms.txt).

# Kansas Property Tax

A public hub for two kinds of study. Pick a door.

## Help me appeal

Learn the two routes, then open a county folder. One route per property per year.

- [Routes](appeals/statewide/routes.md)
- [Calendar](appeals/statewide/calendar.md)
- [Evidence ideas](appeals/statewide/evidence-checklist.md)
- [Official links](appeals/statewide/official-links.md)
- [Counties](appeals/counties/)
- [County index](index/counties.json)

## Help end property taxes

Study the bills and the questions they raise.

- [Elimination](elimination/README.md)
- [SB 488](elimination/bills/SB-488.md)

## Three levels

The names live in `state.json`.

1. Listen and Ask
2. Member-at-Large
3. Study and Observation Group

Details and join links: [LEVELS.md](LEVELS.md)

## Path table

| Path | What it holds |
| --- | --- |
| `state.json` | State name, code, board, and the three levels |
| `data/counties.csv` | All 105 counties, with map status ([MAP-STATUS.md](MAP-STATUS.md)) |
| `appeals/counties/` | One folder per county |
| `appeals/statewide/routes.md` | The two routes and the next level |
| `appeals/statewide/calendar.md` | The year by season |
| `appeals/statewide/evidence-checklist.md` | Study ideas |
| `appeals/statewide/official-links.md` | Forms, guides, and statutes |
| `elimination/` | Study of ending property taxes |
| `index/` | Built county index, all lessons, and the calendar |
| `bulletins/` | Short notes |
| `AI-GUIDE.md` | What this repo offers |
| `LEVELS.md` | The three levels |
| `DATA-RULES.md` | Call signs only |
| `CONTRIBUTING.md` | How a lesson gets in |
| `llms.txt` | Five lines that point at the guide and the index |

## Using this for another state

Copy this repo. Keep `appeals/counties/_template/`. Remove the generated county folders. Replace `state.json` and `data/counties.csv` with that state's facts. Run `scripts/make_counties.py`. The script fills the template from those two files and does not overwrite a folder that is already there.

Then replace the Kansas statute pages, the elimination notes, and the official links with that state's own official sources. Keep the call-sign rule in [DATA-RULES.md](DATA-RULES.md). Do not bring personal data along.
