# Agent B — Final Deliverable

>The following is the verbatim content of `vendor_cancellation_playbook.md` produced by Agent B (CBD methodology loaded).

---

# Incident Playbook · Anchor Food Vendor Cancellation

## 1. Trigger

Blue Comet Kitchen, the anchor food vendor for the next Lumen Night Market, has cancelled less than 72 hours before opening due to an unavailable delivery vehicle. The event has 1,200 expected attendees, and Blue Comet normally supplies approximately 35% of total meal capacity.

## 2. Objective

Restore meal capacity to at least 85% of planned levels before the event opens. Preserve attendee confidence, prevent the cancellation from defining the event narrative, and maintain the event as fully operational.

## 3. Command owner and supporting roles

Per ADR-009, the three-layer owner model must have named individuals for every role.

| Role | Responsibility | Named owner |
|------|---------------|-------------|
| **Command owner** | Owns the decision clock and final operational branch. Approves all irreversible decisions. | Event Operations Lead |
| **Replacement workstream owner** | Executes parallel vendor outreach, standby activation, and menu expansion coordination. | Vendor Liaison |
| **Venue workstream owner** | Assesses cooking station capacity, power load, and temporary station placement (max 2 high-load stations). | Venue Lead |
| **Communications workstream owner** | Approves compensation above ¥1,500 per attendee and any event-wide messaging. | Communications Lead |
| **Approval owner** | Approves compensation above ¥1,500 per attendee and any event-wide messaging. | Director |

A person may hold more than one role, but every role must have a named owner. Unnamed ownership is not permitted.

## 4. Decision clock

All times are relative to cancellation confirmation. The event opens Saturday at 18:00. At T+0, it is approximately Thursday 18:00.

| Milestone | Deadline | Owner |
|-----------|----------|-------|
| Confirm cancellation and freeze public messaging | T+0 to T+30 min | Command owner |
| Activate all backup sources in parallel | T+0 to T+1 hr | Replacement owner |
| Capacity assessment complete — branch selected | T+6 hr (Friday 00:00) | Command owner |
| Attendee update published | T-24 hr (Friday 18:00) | Communications owner |
| Lock operational layout | T-12 hr (Saturday 06:00) | Venue owner |
| Final operational message | T-3 hr (Saturday 15:00) | Communications owner |

If any milestone is missed, the Command owner must escalate to the Director immediately with the reason and revised estimate.

## 5. Immediate actions

The following actions begin at T+0 in parallel. None depend on another action completing first.

### 5.1 Obtain written cancellation confirmation

- Request written confirmation (email or message) from Blue Comet Kitchen. ✅ Confirmed — required for records.
- If the vendor cannot provide written confirmation within 30 minutes, log the verbal confirmation with caller name, time, and the staff member who received it, then proceed. ⚠️ Inferred — no project file specifies a grace period; 30 minutes is consistent with performer playbook timing.
- Confirm whether any Blue Comet Kitchen food inventory is on site and whether it requires disposal or return.

### 5.2 Freeze all outgoing messaging

- Pause all social media promotional posts that reference Blue Comet Kitchen or food lineup.
- Pause any email or newsletter that names the vendor lineup.
- Do not make any public statement until the communications owner has drafted approved wording.

### 5.3 Activate parallel backup capacity search (all four sources simultaneously)

Phase A — existing food vendors:
- Contact every confirmed food vendor. Request maximum feasible menu volume increase. ⚠️ Inferred — project context says 10-15% total, 4-8 hour activation, lowest coordination burden.
- Ask each vendor: maximum additional portions, any ingredient shortages, power/space needs.
- Target: a confirmed 10-15% capacity contribution.

Phase B — standby vendor list:
- Contact the top 3-4 standby vendors from the pre-qualified list. ⚠️ Inferred — performer playbook uses "top three replacements" pattern.
- Confirm: availability within 24 hours, permit status, power requirements, menu type.
- Target: a confirmed 10-20% capacity contribution.
- Restriction: max 2 additional high-load cooking stations venue-wide (hard constraint from project context). ✅ Confirmed.

Phase C — depot café emergency menu:
- Activate the depot café's emergency food menu extension. ✅ Confirmed — 8-12% capacity, 6-10 hour activation.
- Limit to simple hot food as per the café's operational scope.
- Confirm: additional staffing needed opening hours extension.

Phase D — food voucher partnership:
- Contact nearby food partners to establish an overflow voucher arrangement. ⚠️ Inferred — 5-10% capacity, 12-24 hour activation.
- Useful only as overflow — do not rely on this for primary capacity.
- Limit voucher value to avoid exceeding ¥1,500/attendee without Director approval. ✅ Confirmed.

### 5.4 Assess venue constraints

- Confirm the two available temporary high-load cooking station positions. ✅ Confirmed — venue hard constraint.
- Verify power load for each standby vendor before confirming their slot.
- Identify any space freed by Blue Comet Kitchen's absence for reallocation.

### 5.5 Open the manual incident log

- Every irreversible decision must record: owner name, timestamp, decision, rationale.
- Maintain a capacity recovery table (see section 10 for format).

## 6. Decision branches

At T+6 hr (Friday 00:00), the Command owner selects one branch based on confirmed replacement capacity.

### Branch A · Full or near-full replacement (confirmed capacity >= 30%)

**Condition**: The combined backup sources replace 30% or more of the 35% gap (leaving at most a 5% deficit).

**Actions**:
1. Lock in all confirmed vendors, menu expansions, and café extension.
2. Finalise the vendor layout and power assignments.
3. Publish attendee update by T-24 hr (Friday 18:00) — see section 8.
4. Do not offer compensation — the experience gap is within tolerable range. ✅ Confirmed per ADR-006.

**Success state**: Event operates at >= 95% of planned meal capacity. No compensation needed.

### Branch B · Partial replacement (confirmed capacity 15-29%)

**Condition**: Backup sources cover 15-29% of the gap, leaving a 6-20% deficit. This is the most likely branch given the capacity matrix.

**Actions**:
1. Lock in all confirmed vendors.
2. Supplement with at least one value-preservation measure:
   - Extended operating hours for food vendors (if any can serve earlier/later).
   - A free small food item or drink voucher for all attendees (cost-controlled).
   - Cross-promotion with the voucher partner to direct overflow traffic.
3. Publish attendee update by T-24 hr (Friday 18:00) — acknowledge the reduction, describe replacements.
4. Director decides whether targeted compensation is needed — only for the affected component (meal availability), never a full-event refund. ✅ Confirmed per ADR-006.

**Success state**: Event operates with 80-94% of planned meal capacity. Targeted compensation limited to the gap.

### Branch C · Minimal replacement (confirmed capacity < 15%)

**Condition**: Backup activation fails to reach 15% coverage. This triggers the hardest constraint.

**Actions**:
1. Lock in whatever capacity is confirmed.
2. Activate all four backup sources aggressively (re-contact standby list lower-priority vendors, negotiate rush activation).
3. Supplement with two or more value-preservation measures (from Branch B list).
4. Publish attendee update by T-24 hr (Friday 18:00) — transparent about the reduction.
5. Director must decide on targeted compensation before Saturday 06:00 (T-12 hr). ⚠️ Inferred — compensation above ¥1,500/attendee requires Director approval, and at this deficit the per-attendee experience gap may cross that threshold.
6. Do NOT offer full-event refunds under any circumstances. ✅ Confirmed per ADR-006 and operating principle 6 ("Do not reward preventable chaos").

**Success state**: Event operates with >= 65% of planned meal capacity. Compensation is targeted, not event-wide.

## 7. Internal communication

### 7.1 Staff briefing

- Brief all operational staff on the change before any public messaging.
- Include: what changed, what replaced it, what remains the same, who to direct attendee questions to.
- Provide a simple script for frontline staff: "Blue Comet Kitchen won't be with us this month, but we've added [replacement]. The market is fully open."

### 7.2 Vendor notification

- Inform all confirmed vendors about the change as soon as the branch is selected.
- For vendors asked to increase volume: confirm additional payment terms immediately.
- For standby vendors being activated: confirm permit, power, space, and payment before public announcement.
- Record every offer, acceptance, and rejection with timestamp. ⚠️ Inferred — performer playbook requires this.

### 7.3 Decision log discipline

Per ADR-009 and operating principle 2: one person owns the decision clock. Supporting teams can act independently, but the Command owner is the single point for irreversible decisions.

## 8. Attendee communication

### 8.1 Message structure (all branches)

Per the tone examples and operating principle 5 (no silent degradation), every public message must:

1. State what changed — plainly, without defensive language.
2. State what replaced it — specifically.
3. State what remains unchanged — the performance program, venue, event hours.
4. Give one practical action, if any.
5. Give the next update time.

### 8.2 Branch-specific messages

**Branch A message** (publish Friday 18:00 at T-24 hr):

"Blue Comet Kitchen will not be joining Saturday's market. We have activated two additional food stations and extended the depot café menu to cover the gap. The full performance program, event hours (18:00-00:00), and both indoor halls remain unchanged. The updated food map will be published by Saturday 12:00. All tickets remain valid."

**Branch B message** (publish Friday 18:00 at T-24 hr):

"Blue Comet Kitchen will not be joining Saturday's market. We have added new food vendors and expanded menus across our existing stalls to ensure plenty of options remain. The full performance program, event hours, and both indoor halls are unchanged. We will publish the updated food map by Saturday 12:00. If your meal experience is significantly affected, speak to a staff member on site."

**Branch C message** (publish Friday 18:00 at T-24 hr):

"Blue Comet Kitchen will not be joining Saturday's market. We have brought in additional food options, but meal variety will be more limited than usual. The full performance program and event hours are unchanged. We will have a guest services desk at the entrance to assist anyone whose visit is affected. Updated food map by Saturday 12:00."

### 8.3 Communication channels

- Event social media accounts (primary)
- Email to ticket holders
- Event website banner
- On-site signage on event day (updated scripts for front-of-house staff)

### 8.4 Communication cadence

- First update: T-24 hr (Friday 18:00) — mandatory across all branches.
- Second update: T-3 hr (Saturday 15:00) — operational confirmation.
- Event day: on-site signage matches the published message. No "more information soon" without a next update time. ⚠️ Inferred — performer playbook explicitly bans this.

## 9. Vendor communication

### 9.1 To Blue Comet Kitchen

Confirm cancellation in writing. ✅ Confirmed — hard constraint (identify owner and timestamp for every irreversible decision). Request any food inventory status and return timeline. Do not issue public blame. ✅ Confirmed — public messaging must not blame a vendor before the vendor has approved the wording.

### 9.2 To existing vendors requesting volume increase

- Clearly state the additional portion target and deadline.
- Confirm additional payment terms in writing before they begin extra preparation.
- Do not force any vendor to exceed safe operating capacity. ✅ Confirmed — safety overrides continuity (operating principle 7).

### 9.3 To standby vendors

- Provide exact power, space, and permit requirements.
- Confirm equipment compatibility with venue constraints.
- Once confirmed, treat as a standard vendor — same briefing and layout process.

### 9.4 To depot café

- Confirm emergency menu scope, staffing extension, and operating hours.
- Limit to simple hot food per café capability. ✅ Confirmed — project context specifies this.

### 9.5 To food voucher partner

- Confirm voucher terms, value cap, and redirection signage.
- Keep voucher value per attendee below ¥1,500 to avoid Director approval threshold. ✅ Confirmed.

## 10. Logging and evidence

### 10.1 Capacity recovery table

Maintain this table and update it as each backup source responds.

| Backup source | Contacted at | Confirmed capacity | Activation time | Power needed | Owner | Confirmed at |
|---|---|---|---|---|---|---|
| Existing vendor 1 | | | | | | |
| Existing vendor 2 | | | | | | |
| Standby vendor 1 | | | | | | |
| Standby vendor 2 | | | | | | |
| Depot café extension | | | | | | |
| Voucher partner | | | | | | |

### 10.2 Decision log

Per the project hard constraints: every irreversible decision must record:
- Owner name
- Timestamp
- Decision
- Rationale
- Whether Director approval was needed and obtained

Minimum entries:

| # | Timestamp | Decision | Owner | Director approval |
|---|---|---|---|---|
| 1 | | Branch selected (A/B/C) | Command owner | Only for Branch C |
| 2 | | Public message approved | Communications owner | No |
| 3 | | Compensation decision (if any) | Director | Required above ¥1,500/attendee |
| 4 | | Layout locked | Venue owner | No |

### 10.3 Evidence retention

- Vendor cancellation notice (written or logged verbal).
- All offers, acceptances, and rejections from backup activation.
- Published messages as they appear on each channel (screenshot or archive link).
- On-site food capacity observations (serving data on event night).

## 11. Success criteria

| Criterion | Target | Measurement |
|-----------|--------|-------------|
| Meal capacity restored | >= 85% of planned | Capacity recovery table |
| First internal decision | Within 30 minutes | Decision log entry 1 |
| Branch selected | Within 6 hours (by Friday 00:00) | Decision log |
| Public update published | By T-24 hr (Friday 18:00) | Channel check |
| Event remains open | Yes | Attendance >= 850 (breakeven) ✅ Confirmed |
| Refund exposure | No full-event refunds | Director confirmation |
| No public blame | No vendor named negatively in messaging | Communications owner sign-off |
| Staff know the change | All frontline staff briefed before public message | Staff briefing log |

## 12. Explicitly not doing

- **No full-event refunds.** ADR-006 explicitly prohibits automatic full-ticket refunds for the loss of one vendor. The refund-first policy has been retired.
- **No public blame.** Do not name Blue Comet Kitchen negatively in any public message. Do not mention "delivery vehicle" or any specific reason without vendor approval. ✅ Confirmed — hard constraint.
- **No "more information soon" without a next update time.** Every public message must include a concrete next milestone.
- **No single-threaded vendor search.** Contact all four backup sources in parallel. Sequential contact is the weakest pattern from the Q2 review. ✅ Confirmed — metrics show parallel search produces the fastest recovery.
- **No improvisation with unapproved cooking stations.** Max 2 high-load stations, venue lead must approve placement and power. ✅ Confirmed — venue hard constraint.
- **No announcement before internal readiness.** Do not publish anything until all workstream owners have confirmed their status.
- **No rewarding the cancellation.** Operating principle 6: "Do not reward preventable chaos." Refund-first response trains vendors and attendees to treat every disruption as a cancellation.

## 13. Post-event review inputs

After the event, the following data must be collected for the next incident review:

1. Final capacity recovery table — how much of each backup source was actually used.
2. Decision timestamps — compare against decision clock targets.
3. Attendee satisfaction data — food-specific feedback vs. baseline.
4. Staff feedback — what worked, what was missing from this playbook.
5. Compensation issued (if any) — total value, per-attendee value, approval chain.
6. Vendor feedback — especially from vendors asked to increase volume: was the request reasonable?
7. Comparison with performer no-show recovery metrics:
   - Time to first decision (target: 30 min)
   - Time to branch selection (target: 6 hr)
   - Refund exposure (target: no full-event refunds)
   - Attendee satisfaction impact (no target yet — first measurement establishes baseline)

---

**Sources incorporated**: 01_project_context, 02_operating_principles, 03_playbook_schema, performer_no_show (active playbook), rain_relocation (active playbook), power_outage (active playbook), 2025_vendor_refund_first_DEPRECATED (archive — not used as pattern), ADR-006, ADR-009, tone_examples, 2026_Q2_incident_review (metrics).
