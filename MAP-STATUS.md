For entertainment and educational purposes only. Not legal or tax advice. Information is valid only as of the date it was last checked and is not valid after that date.

# County map status

`data/counties.csv` has two columns that track whether each county's property taxes are mapped: its taxing districts, their mill levies, and "who taxes this spot."

| Column | Meaning |
|---|---|
| `map_status` | One of the values below |
| `map_checked` | Date the status was last checked (YYYY-MM-DD), blank if never |

| `map_status` | Meaning | Map mark |
|---|---|---|
| `mapped` | Mapped from official sources and verified | solid fill, ✓ |
| `review` | Mapped by a member, waiting for a second member to verify | stripes, ◐ |
| `working` | Being mapped now | dots, ⏳ |
| `none` | Checked: no usable website, GIS or API yet; proof links are in the county folder | cross-hatch, ✕ |
| `open` | Not started | empty, ○ |

Marks use shape and pattern, never color alone.

Maps cover counties and taxing districts only. No parcels with owner names, no addresses (see [DATA-RULES.md](DATA-RULES.md)).

The BlueprintLiberty.com Team Sync plugin and the public map on RuntimeRepublic.github.io read this file. Change a status through a reviewed pull request.
