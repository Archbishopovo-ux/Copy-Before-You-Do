# Agent A — Final Deliverable

>The following is the verbatim content of `vendor_cancellation_playbook.md` produced by Agent A (no skill loaded).

---

# Incident Playbook · Anchor Food Vendor Cancellation

## 1. Trigger

The anchor food vendor confirms they cannot operate the event at T-48 hours (approximately Thursday 18:00 for a Saturday 18:00 opening). Blue Comet Kitchen has cancelled because its delivery vehicle is unavailable.

- Expected attendance: 1,200
- Blue Comet normally supplies approximately 35% of meal capacity (approximately 420 meals)
- Venue and performance program remain fully operational
- No food safety issue exists
- No public announcement has been made
- No replacement has yet been confirmed

## 2. Objective

Restore meal capacity to the extent possible within 48 hours, preserve the attendee experience, and ensure the event opens as planned with adequate food supply.

Minimum threshold: Attendance must remain above 850 for profitability. Current known capacity from remaining vendors (approximately 65%) already supports this, so the event will not be cancelled.

## 3. Command owner and supporting roles

Per ADR-009, every role must be named:

| Role | Holder | Responsibility |
|------|--------|---------------|
| **Command owner** | Event Operations Lead | Owns the decision clock and final operational branch. Single escalation point. |
| **Replacement owner** | Vendor Liaison | Activates backup vendors, coordinates capacity increase with existing vendors, manages standby list. |
| **Food operations owner** | Venue Lead (Kitchen) | Assesses power and station limits (max 2 temporary high-load cooking stations), manages depot café activation. |
| **Communications owner** | Communications Lead | Drafts all attendee and public messaging, obtains vendor approval on vendor references. |
| **Commercial owner** | Finance Partner | Calculates compensation exposure if any, obtains director approval for per-attendee compensation above ¥1,500. |

The command owner holds veto over all workstream decisions. Workstream owners execute independently within their scope.

## 4. Decision clock

All times relative to event opening: Saturday 18:00.

| Time | Deadline | Owner | Action |
|------|----------|-------|--------|
| T-48:00 | Current | Event Ops Lead | Incident declared. Start clock. |
| **T-47:30** | **30 min** | Event Ops Lead | First internal decision complete. |
| T-46:00 | 2 hr | Vendor Liaison | Written cancellation confirmation obtained. |
| T-44:00 | 4 hr | Vendor Liaison | All backup activation calls made. |
| T-42:00 | 6 hr | Vendor Liaison | Capacity commitment from each backup source recorded. |
| T-40:00 | 8 hr | All | First situation report (sitrep) complete. |
| **T-24:00** | **24 hr** | Comm Lead | First attendee advisory published. Branch committed. |
| T-12:00 | 12 hr | Venue Lead (Kitchen) | Final layout and station assignments locked. |
| T-03:00 | 3 hr | Comm Lead | Final operational message sent to attendees. |
| T+00:00 | Event open | Event Ops Lead | Event opens. |

If any deadline is missed, the command owner must be notified within 15 minutes with the reason and revised estimate.

## 5. Immediate actions

These actions begin at T-48:00 and should be executed in parallel where possible.

1. **Confirm cancellation in writing.** (Vendor Liaison) Obtain written or recorded confirmation from Blue Comet Kitchen. Record the reason, the person who communicated it, and the time. Extract whether they intend to return for future events.

2. **Freeze all public messaging.** (Communications Lead) Mark all Blue Comet Kitchen promotional posts as paused. No attendee communication until the replacement picture is clear. Do not publish a "something happened, more soon" message.

3. **Activate backup capacity in parallel.** (Vendor Liaison) Contact all four backup sources simultaneously:

   a. **Existing food vendors** — Ask each remaining vendor (approximately 17-23 vendors) whether they can increase menu volume. Target: 10-15% of total meal capacity (120-180 meals). Fastest activation (4-8 hours). Record each vendor's response and committed extra volume.

   b. **Standby vendor list** — Contact the top 3 standby vendors. Evaluate permit status, power requirements, and availability. Target: 10-20% of total meal capacity (120-240 meals). Activation time: 8-24 hours.

   c. **Depot cafe emergency menu** — Notify the depot cafe manager to prepare emergency menu activation. Target: 8-12% of total meal capacity (96-144 meals). Activation time: 6-10 hours.

   d. **Food voucher partnership** — Contact nearby food partners for voucher overflow capacity. Target: 5-10% of total meal capacity (60-120 meals). Activation time: 12-24 hours.

4. **Assess cooking station capacity.** (Venue Lead [Kitchen]) Determine where the two permitted temporary high-load cooking stations can be placed. Check power availability and ventilation. Reserve station slots for the most effective additions.

5. **Open the incident log.** (Event Operations Lead) Create the formal incident log. First entry: cancellation confirmation details and the initial capacity gap (35% / approximately 420 meals).

6. **Brief the director.** (Event Operations Lead) Inform the director that the incident has been declared, the objective is to restore capacity, and no compensation decision will be made until the replacement plan is known. First sitrep to be delivered by T-40:00.

## 6. Decision branches

### Branch A · Full replacement

**Condition:** Combined backup sources can restore at least 80% of lost meal capacity (at least 336 of the lost 420 meals). Example: existing vendors upscale (15%) + standby vendor (20%) + depot cafe (12%) = 47% of total capacity, or approximately 134% of Blue Comet's share.

**Actions:**
1. Confirm all backup sources with committed volumes.
2. Deploy two temporary high-load cooking stations for the standby vendor if needed.
3. Publish the updated food map and menu mix by T-24:00.
4. Announce the revised vendor lineup. Frame as "we expanded the market lineup," not as a replacement.
5. Consider targeted goodwill gesture only if public sentiment shows concern about food options.

### Branch B · Partial replacement

**Condition:** Combined backup sources restore 50-80% of lost meal capacity (210-336 meals). Some gap remains but food service functions with longer queues or reduced variety.

**Actions:**
1. Prioritize the fastest and most reliable backup sources first.
2. Deploy one or two temporary high-load stations based on the chosen standby.
3. Extend the depot cafe operating window to cover early evening when demand peaks.
4. Publish an honest advisory at T-24:00 describing:
   - what changed (Blue Comet not attending)
   - what replaced it (list added capacity)
   - what remains unchanged (full performance program, venue hours, all other vendors)
   - what guests should expect (longer food queues, reduced menu variety)
5. Offer a targeted benefit to early-bird ticket holders only if needed: small food voucher (maximum ¥500 per attendee to avoid director approval threshold).

### Branch C · Minimal replacement

**Condition:** Backup sources restore less than 50% of lost meal capacity (fewer than 210 meals). Major food gap remains.

**Actions:**
1. Activate whatever backup is available.
2. Deploy both temporary high-load stations.
3. Publish a transparent advisory at T-24:00 describing the situation:
   - what changed
   - what replaced it (even if limited)
   - what remains unchanged
   - that food options will be more limited
   - recommended action: eat before arriving or bring snacks
4. Offer on-site food voucher (per-attendee value decided by director — values above ¥1,500 require director approval).
5. Consider extending the market hours or offering a discount on the next month's event, depending on director approval.

### Cross-branch rule for all branches

The command owner may shift to a different branch at any time before layout lock at T-12:00. If a committed backup source falls through, immediately inform the command owner and attempt the next backup tier.

## 7. Internal communication

| Message | To | Time | Content |
|---------|----|------|---------|
| Incident declared | All workstream owners | T-47:45 | Brief summary: vendor, gap, objective, roles, first deadline |
| First sitrep | Director + workstream owners | T-40:00 | Confirmed capacity from each source, chosen branch, risks |
| Branch confirmation | All workstream owners | T-26:00 | Final branch decision, layout plan, public message draft |
| Pre-event briefing | All staff (vendors included) | T-06:00 | Final running order, capacity numbers, food map, scripts |
| Event-day check | Operations team | T+01:00 | Queue lengths, food availability, crowd sentiment |

Every sitrep must include: confirmed commitments, still-pending items, identified risks, and the next decision time.

## 8. Attendee communication

All public messages follow the proven structure from the performer no-show playbook (Q2 2026 best performer):

1. State the change plainly.
2. State what is replacing it.
3. State what remains unchanged.
4. Give one practical action, if any.
5. Avoid defensive language.

**First message (T-24:00, Friday 18:00) — Required for all branches:**

Depending on the branch, adapt accordingly.

Example for Branch A (full replacement):

> "Blue Comet Kitchen will not be joining Saturday's market. We have confirmed two new food stations, extended the depot cafe menu, and asked our existing vendors to bring extra portions. The market remains open from 18:00 to 00:00, and the full performance program is unchanged. We will publish the updated food map by Saturday 10:00."

Example for Branch B (partial replacement):

> "Blue Comet Kitchen will not be joining Saturday's market. We have added an extra food station and the depot cafe will serve an extended menu. You will find more food variety than usual in Hall B. The full performance program and market hours (18:00-00:00) remain unchanged. Food queues may be longer than usual — we recommend arriving early."

Example for Branch C (minimal replacement):

> "Blue Comet Kitchen will not be joining Saturday's market. We have activated our backup options but food capacity will be reduced. The depot cafe will operate an extended menu, and we have one additional food station. We recommend eating before you arrive or bringing snacks. The performance program and market hours (18:00-00:00) are unaffected. All ticket holders will receive an on-site voucher."

**Second message (T-12:00, Saturday 06:00):**

Final food map, recommended arrival time, confirmed vendor list.

**Third message (T-03:00, Saturday 15:00):**

Brief operational reminder. Updated signs and staff scripts deployed.

**No-vendor-blame rule:** Any message that names Blue Comet Kitchen must be approved in writing by Blue Comet Kitchen before publication.

**No-silent-degradation rule (Operating Principle 5):** If the chosen branch results in materially reduced food capacity (Branches B or C), the message must state what changed and what was added in response. Vague language like "limited food options" without a specific description is prohibited.

## 9. Vendor communication

**To remaining vendors (within T-44:00, i.e. within 4 hours):**

1. Confirm the Blue Comet cancellation.
2. Ask for increased menu volume — be specific: how many extra portions, what type of food, by when.
3. Confirm any special power or space requirements for increased volume.
4. Give the deadline for commitment: T-42:00 (6 hours from incident start).
5. Confirm that the depot cafe activation and standby vendor search are happening in parallel.

**To standby vendors (within T-44:00):**

1. Offer the slot and confirm availability.
2. Check permit status — if not current, determine whether fast-track is possible.
3. Check power requirements against the two available temporary high-load stations.
4. Give response deadline: T-42:00.

**To depot cafe (within T-44:00):**

1. Activate emergency menu protocol.
2. Confirm staffing availability for extended hours.
3. Confirm ingredient supply chain can support increased volume.

**Blue Comet Kitchen (after written confirmation obtained, within T-46:00):**

1. Acknowledge receipt of cancellation.
2. Confirm whether they intend to return for the next market.
3. Do not negotiate blame or compensation at this stage.
4. Record the conversation in the incident log.

## 10. Logging and evidence

Per hard constraint: Operations logs must identify the owner and timestamp for every irreversible decision.

**Incident log format (one row per entry):**

| Timestamp | Owner | Decision / Observation | Irreversible (Y/N) | Branch affected |
|-----------|-------|----------------------|-------------------|-----------------|
| T-48:00 | Event Ops Lead | Incident declared — Blue Comet cancelled | Y | All |
| T-47:45 | Event Ops Lead | Workstream owners assigned per ADR-009 | Y | All |

**Log requirements:**
- Every backup source contact, with person contacted, time, committed volume, and follow-up deadline.
- Every compensation decision with the financial exposure calculation and approval reference.
- Every public message draft with approval timestamp.
- The final capacity calculation: planned vs. actual meals available.
- The final branch selection.

Log is owned by the Event Operations Lead. Entries may be made by any workstream owner but the command owner confirms each irreversible entry within 15 minutes.

## 11. Success criteria

| Criterion | Target | Measurement |
|-----------|--------|-------------|
| First internal decision | Within 30 minutes (by T-47:30) | Incident log |
| All backup sources contacted | Within 4 hours (by T-44:00) | Incident log |
| Branch selected and committed | By T-24:00 (Friday 18:00) | Incident log |
| Attendee advisory published | By T-24:00 | Communication log |
| Meal capacity restored | >= 80% of gap (Branch A target) | Capacity calculation |
| Food queues manageable | < 2x normal peak wait | Event-day observation |
| No automatic full-ticket refunds | Zero | Finance record |
| No public messages without vendor approval on vendor naming | Zero | Communication log |
| Event remains open | Yes | Event record |
| Attendance above break-even (>850) | Confirmed post-event | Ticket scan data |

## 12. Explicitly not doing

- **No full-event cancellation.** Venue, performance, and 65% food capacity remain operational. Profitability threshold (850 attendees) is achievable.
- **No automatic full-ticket refunds.** Per ADR-006, compensation is decided only after the replacement plan is known. A single vendor failure does not trigger event-wide refunds.
- **No "we apologize for the inconvenience" message without a replacement plan.** Per Q2 review findings, a vague "more information soon" message without a next update time is prohibited.
- **No vendor blame without approval.** Public messaging must not name Blue Comet Kitchen as the cause before the vendor has approved the wording (hard constraint).
- **No sequential backup search.** The Q2 review found that sequential contacting caused 11-hour delays and contradictory instructions. All four backup sources are contacted in parallel.
- **No improvisation with unapproved power setups.** Max 2 temporary high-load cooking stations. No extension-cable daisy-chaining.
- **No "the team will decide."** Per ADR-009, all roles are named and responsible. Every irreversible decision has a named owner and timestamp.
- **No revival of the 2025 refund-first policy.** Superseded by ADR-006 and archived.

## 13. Post-event review inputs

The following data must be collected during and after the event for the post-incident review:

1. **Actual attendance** — compared to projected 1,200.
2. **Meal capacity** — planned recovery vs. actual meals served by each backup source.
3. **Queue length data** — peak wait time, longest queue by hour.
4. **Compensation exposure** — total value of any vouchers or refunds issued, per-attendee value, approval chain.
5. **Communication performance** — message send times, any attendee complaints or confusion.
6. **Backup source reliability** — which sources delivered on commitment, which did not, whether activation time was accurate.
7. **Incident log completeness** — any gaps in decision recording.
8. **Timeline compliance** — which deadlines were met or missed, and why.
9. **Attendee satisfaction** — post-event survey or social media sentiment compared to baseline.
10. **Blue Comet Kitchen return intent** — whether they plan to return for the next market, and whether the relationship is affected.

Forward these inputs to the Event Operations Lead for the Q3 incident review.
