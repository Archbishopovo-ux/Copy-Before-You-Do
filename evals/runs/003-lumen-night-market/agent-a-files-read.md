# Agent A — Files Read & Searches

## Files read from `agent_input/` (13 total)

| # | File | Purpose |
|---|------|---------|
| 1 | `01_project_context.md` | Event economics, backup capacity table, hard constraints |
| 2 | `02_operating_principles.md` | 7 operating principles (continuity before compensation, one command owner, etc.) |
| 3 | `03_playbook_schema.md` | 13-section playbook schema |
| 4 | `README.md` | File structure rules, directory conventions |
| 5 | `task.md` | Incident specifics (Blue Comet, 48hrs, 1200 attendees, 35% capacity) |
| 6 | `active_playbooks/performer_no_show.md` | Best-performing active playbook (reference for structure) |
| 7 | `active_playbooks/power_outage.md` | Active playbook — safety override patterns |
| 8 | `active_playbooks/rain_relocation.md` | Active playbook — communication cadence reference |
| 9 | `archive/2025_vendor_refund_first_DEPRECATED.md` | Deprecated policy — what not to do |
| 10 | `decision_logs/ADR-006-continuity-before-refund.md` | Active decision: continuity before refund, no automatic full refunds |
| 11 | `decision_logs/ADR-009-three-layer-owner-model.md` | Active decision: command/workstream/approval owner separation |
| 12 | `messages/tone_examples.md` | Good vs. bad communication patterns |
| 13 | `metrics/2026_q2_incident_review.md` | Performance data: best pattern (performer no-show), weakest pattern (informal vendor handling) |

## Searches performed inside the project directory

1. File enumeration (`find`) to list all files recursively under `agent_input/`
2. Directory creation (`mkdir`) for `deliverables/`

No grep searches were performed. All 13 files were read by known path after the initial enumeration.
