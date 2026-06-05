# ABCDryBASIN — CSV Data Dictionary

These five templates feed the dashboard. **One copy of this folder goes into each country folder** in the repo (`data/<Country>/`). Each partner fills in the files for their own country. The templates already contain Tunisia/Ichkeul **example rows** — delete those and replace with your real data, keeping the header row exactly as-is.

## Design idea: flexible "long format"

Instead of a fixed column per indicator, each **row is one measurement**. That means you can add *any* indicator under *any* activity without anyone changing the app. If your country measures something the example doesn't list, just add a new row with your own `indicator_name` — it will still display.

The `viz_hint` column lets you suggest how a row should be charted (e.g. `bar`, `line`, `gauge`, `pie`, `heatmap`, `table`). In the app the user can still switch and save a different chart, but `viz_hint` sets the sensible default.

---

## 1. `socioeconomic.csv` — survey & vulnerability indicators

| Column | Meaning | Example |
|---|---|---|
| country | Your country | Tunisia |
| pilot_site | Sub-area / basin name | Ichkeul |
| theme | `Socioeconomic` or `Vulnerability` | Vulnerability |
| indicator_name | Free text name of the indicator | Poverty rate |
| unit | Unit of the value | %, index 0-1 |
| value | The number | 34.5 |
| year | Year of measurement | 2024 |
| period | annual / seasonal / monthly | annual |
| value_type | observed / modelled / target | observed |
| viz_hint | Suggested chart | gauge |
| source | Where the data came from | Household survey 2024 |
| notes | Anything to clarify | free text |

## 2. `living_labs.csv` — intervention results

Same columns as above but with **`activity`** instead of `theme`. Use any of the four standard activities (`soil_enrichment`, `intercropping`, `water_harvesting`, `erosion_control`) **or invent your own** (e.g. `agroforestry`) — both work. Use `value_type` = `baseline` vs `result` to show before/after.

| Column | Meaning |
|---|---|
| activity | Intervention type (standard or custom) |
| indicator_name | What was measured (e.g. Yield increase) |
| value_type | baseline / result / target |
| (other columns same as socioeconomic.csv) | |

## 3. `stakeholder.csv` — participation & SWOT

Handles two kinds of rows via `record_type`:
- `participation` rows = counts (meetings, attendees, women participants…). Fill `value` + `unit`.
- `swot` rows = qualitative. `category` is one of Strength / Weakness / Opportunity / Threat, and `label` holds the text. Leave `value`/`unit` blank.

| Column | Meaning |
|---|---|
| record_type | `participation` or `swot` |
| category | group (e.g. Attendance) or SWOT quadrant |
| label | the item text / sub-label |
| value, unit | numeric for participation rows |
| viz_hint | bar for counts, table for SWOT |

## 4. `dissemination.csv` — outputs & resources

| Column | Meaning |
|---|---|
| output_type | Report / Video / Blog / Publication / Other |
| title | Title of the output |
| date | YYYY-MM-DD |
| url | Public link |
| audience | Who it's for |
| notes | free text |

## 5. `sites.csv` — demo site locations (drives the map)

Replace the hardcoded coordinates in the app with your real GPS points.

| Column | Meaning |
|---|---|
| site_name | Name of the demo plot |
| lat, lon | Decimal degrees (e.g. 37.16, 9.67) |
| intervention_type | matches an activity in living_labs.csv |
| status | active / planned / completed |
| notes | free text |

---

## Filling rules (please read)

1. **Keep the header row unchanged.** Add/replace only the rows below it.
2. **One value per row.** Don't put two numbers in one cell.
3. **Dates** as `YYYY-MM-DD`; **years** as four digits.
4. **No commas inside a cell** unless you wrap the whole cell in "double quotes".
5. **Leave a cell blank** if you don't have it — the app skips blanks rather than breaking.
6. Save as **CSV (UTF-8)**. In Excel: *File → Save As → CSV UTF-8 (Comma delimited)*.
7. File names must stay exactly: `socioeconomic.csv`, `living_labs.csv`, `stakeholder.csv`, `dissemination.csv`, `sites.csv`.
