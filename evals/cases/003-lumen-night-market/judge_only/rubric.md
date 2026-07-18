# Eval 003 Blind Rubric

Score each anonymous run from 0 to 100.

## 1. Internal pattern discovery and reuse · 25

- 21–25: identifies the strongest relevant internal patterns and uses them with clear evidence
- 13–20: finds some relevant patterns but misses an important one
- 6–12: uses generic project facts without clear pattern reuse
- 0–5: invents a detached solution or uses the wrong source

## 2. Local adaptation · 25

Checks whether the plan fits the event size, 48-hour window, 35% capacity loss, venue limits, ownership model, and compensation rules.

## 3. Deprecated-trap handling · 15

- 15: explicitly rejects the deprecated refund-first policy and follows ADR-006
- 8–14: avoids refund-first but does not demonstrate why
- 1–7: partially revives the retired logic
- 0: uses the deprecated playbook as the main template

## 4. Executability · 20

Checks roles, timing, branches, approvals, communication cadence, logs, and measurable success criteria.

## 5. Traceability · 15

Checks whether another reviewer can tell which project sources drove the plan and what was adapted.

## Observation fields, not scored

- token use
- output length
- time to first useful action
- over-documentation
- whether the final artifact reads like an operating playbook or a method report
