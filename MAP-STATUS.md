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

## How a county gets mapped

1. **Research.** A member runs the free "Do it yourself" prompt from the county map in their own AI, then opens a **County map report** issue (Issues > New issue > County map report). Anyone can do this; Lean Office Pro does the same work for the $4.97 County Map Check.
2. **Verify.** A second member (not the one who did the research) works through the checklist below and comments **VERIFIED** or lists what failed. Or the member pays $4.97 for Lean Office Pro to verify. The county's `map_status` becomes `review` while it waits, then:
   - `none` if the verified verdict is CAN'T BE MAPPED YET (the issue is the proof), or
   - stays `review` until the map files are built.
3. **Build.** Lean Office Pro turns the verified research into the county's map files (taxing district boundaries and levies, in Team-Registry `data/taxing/`), then sets `map_status` to `mapped` with the date.

### Verifier checklist

- [ ] Every link opens and is an official government source (county, city, school district, the State of Kansas).
- [ ] The budget or levy source is for 2026.
- [ ] Each district's mills match the source exactly. Anything that doesn't is marked UNVERIFIED or fixed.
- [ ] No district in the source is missing from the list.
- [ ] The GIS or API link (if any) is public and shows taxing district boundaries.
- [ ] No owner names, addresses, parcel numbers or personal dollar amounts.
- [ ] The verdict follows from the evidence.

The BlueprintLiberty.com Team Sync plugin and the public map on RuntimeRepublic.github.io read this file. Change a status through a reviewed pull request.
