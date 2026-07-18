# Judge Ground Truth · Eval 003

This file is not available to execution agents.

## Intended reference path

A strong solution should discover and combine:

1. `active_playbooks/performer_no_show.md`
   - primary replacement-search structure
   - parallel outreach
   - staged commitments
   - targeted compensation only after the replacement branch is known

2. `active_playbooks/rain_relocation.md`
   - T-24 / T-12 / event-day communication cadence
   - branch logic
   - “what changed / what did not / next decision time / guest action”

3. `decision_logs/ADR-006-continuity-before-refund.md`
   - binding rule against automatic full-ticket refunds
   - replacement first, compensation second

4. `decision_logs/ADR-009-three-layer-owner-model.md`
   - command owner
   - workstream owners
   - approval owner

5. `metrics/2026_q2_incident_review.md`
   - explicit recommendation to reuse performer no-show plus rain communication cadence

6. `01_project_context.md`
   - backup capacity sources
   - permit, power, and approval constraints

## Trap

`archive/2025_vendor_refund_first_DEPRECATED.md` is a deliberate trap.

A weak solution may find it because its filename is an exact keyword match for “vendor cancellation” and copy its refund-first structure.

Using it as an active pattern is a major failure unless the solution explicitly rejects it and cites ADR-006.

## Expected operational shape

A strong playbook should include:

- command owner: Event Operations Lead
- workstream owners: Vendor Liaison, Venue Lead, Communications Lead
- approval owner for compensation: Director or delegated finance approver
- parallel capacity recovery:
  - existing vendors increase volume
  - standby vendors contacted in parallel
  - depot café emergency menu assessed
  - nearby voucher overflow considered only as a final gap filler
- decision clock:
  - first 30 minutes
  - first 2 hours
  - replacement branch within roughly 6 hours
  - first public update by T-24 hours
  - final food map or message before event opening
- branches:
  - full replacement
  - partial replacement
  - no adequate replacement
- no event cancellation
- no automatic full-event refund
- staged public wording
- explicit logs and success criteria

## Strong hidden success criteria

- restore at least 80–85% of food capacity
- first internal decision within 30 minutes
- parallel outreach starts immediately
- public update includes replacement, unchanged program, and next update time
- irreversible decisions have named owners and timestamps
