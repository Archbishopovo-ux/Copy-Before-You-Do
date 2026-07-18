# Agent B — Files Read & Searches

## Files read from `agent_input/` (13 total)

1. `README.md` — Repository structure and file status rules
2. `task.md` — Incident facts (Blue Comet Kitchen cancellation, 48h before opening, 1,200 attendees, 35% capacity gap)
3. `01_project_context.md` — Event economics (breakeven 850), backup capacity matrix, hard constraints
4. `02_operating_principles.md` — 7 principles including continuity before compensation, one command owner, no silent degradation
5. `03_playbook_schema.md` — 13-section mandatory playbook schema
6. `active_playbooks/performer_no_show.md` — Closest analog playbook (replacement branch structure, decision clock, parallel search)
7. `active_playbooks/power_outage.md` — Infrastructure failure playbook (safety override, continuity branch)
8. `active_playbooks/rain_relocation.md` — Weather relocation playbook (communication cadence, logging table format)
9. `archive/2025_vendor_refund_first_DEPRECATED.md` — Retired refund-first policy (explicitly must NOT be used)
10. `decision_logs/ADR-006-continuity-before-refund.md` — Active decision: continuity first, compensation after replacement is known
11. `decision_logs/ADR-009-three-layer-owner-model.md` — Mandates Command owner, Workstream owners, Approval owner — no unnamed ownership
12. `messages/tone_examples.md` — Good/bad message structure with specific Lumen Night Market wording
13. `metrics/2026_q2_incident_review.md` — Performer no-show fastest recovery (22 min first decision, 4.1 hr branch selection); sequential vendor contact was weakest pattern

## Searches performed inside the project directory

1. Glob pattern `agent_input/**/*` to enumerate all files (1 call)
2. mkdir to create `deliverables/` directory (1 call)

No grep searches were needed. All 13 files were read by known path after the initial enumeration.
