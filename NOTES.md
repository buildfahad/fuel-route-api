# NOTES

Working notes for Fuel Route API, Decisions, reasons and open questions

## Decided

| Topic | Decision | Reason |
|---|---|---|
| Input | "City, ST", resolved from the offline US cities file. Raw lat/lon as an optional fallback (not yet decided). | Keept routing API calls to a minimum (spec: ideally 1). |
| Python | 3.14 (pinned using uv), requires python = ">=3.12" |   |
| Packages | django, djangorestframework |  |

