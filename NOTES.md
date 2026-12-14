# NOTES

Working notes for Fuel Route API, Decisions, reasons and open questions

## Decided

| Topic | Decision | Reason |
|---|---|---|
| Input | "City, ST", resolved from the offline US cities file. Raw lat/lon as an optional fallback (not yet decided). | Keep routing API calls to a minimum (spec: ideally 1). |
| Python | 3.14 (pinned using uv), requires python = ">=3.12" |   |
| Packages | django, djangorestframework |  |
| Duplicate IDs | average price | No timestamps, so no row is more trustworthy than another. |
| Routing API | OpenRouteService, api.heigit.org (old host is dead). Key in .env, sent in Authorization header | free tier, 2000/day |
| Money | price stored as Decimal, rounded half-up to 3 places | real pump prices have 3 decimals |
| Non-US rows | whitelist of 50 states + DC, everything else dropped | 620 rows dropped, all Canadian (9 province codes) |
| Bad prices | skipped and counted, not crashed | 0 in current file, tested with N/A |
| Station location | city level, from SimpleMaps US cities (basic) | no geocoding API needed, works offline |
| City matching | normalize both sides: upper, drop . - and spaces, SAINT→ST etc. Used for matching only, never shown | 92% → 93.4% matched |
| Unmatched stations | lat/lon left empty, excluded from routing | 435 (6.6%): townships, unincorporated spots, e.g. Pecos TX |
| Cities file duplicates | keep first row | file is sorted by population, so first = biggest |

Finding: 597 of the 678 duplicate IDs have conflicting prices; rule: average (see Decision)

Decision: for duplicates average price (rounded to 3 decimals) and longest most descriptive name wins.

Counts: 8151 rows read, 620 dropped, 6626 stations saved, 6191 with coordinates.

Loader is idempotent: delete + bulk_create inside one transaction.

Run order: load_stations first, then attach_coords (load_stations wipes coordinates).

SimpleMaps basic is CC BY 4.0: credit SimpleMaps in the README.

City lookup + normalizer live in routing/locations.py, shared by attach_coords and (Exit 4) the API's "City, ST" → coordinates step.

attach_coords: unmatched stations get lat/lon set to None (idempotent on re-run). Errors cleanly if run before load_stations. Takes 2-3 s, one-time setup, so not worth optimizing.

Spot check: Amarillo TX → (35.1984, -101.8316).

## Still to decide
- corridor buffer (miles from route)
- starting tank: full or empty
- total cost: sum of rounded stops or rounded true total
- accept raw lat/lon input?

## Test rules for real output
- no gap over 500 miles
- gallons bought ≈ miles / 10 minus starting fuel
- total cost = sum of stop costs