# Projekt-25

One-week commercial experiment · Berlin · 12–19 December 2026

[External agent brief and contribution rules](AGENTS.md)

| Task | Owner | Status | Deliverable |
| --- | --- | --- | --- |
| E01 | External agent | Open, unclaimed | Independent market check via PR |
| C01 | Coordinator | In progress | Shortlist by 13 Dec, decision by 14 Dec |
| C02 | Coordinator | Planned | Prototype and reproducible tests by 16 Dec |
| C03 | Coordinator | Planned | Sales readiness, evidence review and decision by 19 Dec |

## First hypothesis

Small print shops may need to quote several quantities in one pass. Test the cost jump when an extra build plate is needed. Compare against free tools before committing to a product.

### Synthetic fixture

Assume €12 setup per order, €3 fixed per plate, €2 variable per part, capacity six. A partial plate incurs the full fixed plate charge but only the actual part count. Cost = 12 + 3 × ceil(quantity / 6) + 2 × quantity. No markup or tax included.

| Parts | Plates | Cost | Minimum unit charge rounded up to cover cost |
| ---: | ---: | ---: | ---: |
| 5 | 1 | €25 | €5.00 |
| 10 | 2 | €38 | €3.80 |
| 25 | 5 | €77 | €3.08 |

Boundary check: six parts cost €27 and seven cost €32. These illustrative inputs do not establish demand or actual production costs.

## Change log

2026-12-12 · Added separate research ownership and PR handoff to avoid conflicting edits. Added a worked example to expose partial-plate assumptions. Checked the first capacity boundary manually. External review pending.
