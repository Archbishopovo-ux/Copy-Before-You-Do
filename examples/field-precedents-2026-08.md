# Field Precedents: Know, Infer, Misunderstand

> These are distilled field cases, not a success wall.
>
> They do not prove CBD always improves results. They preserve recurring boundaries that appeared across different tasks and hosts.

## 1. Strong execution on the wrong local model

A capable Agent investigated a Windows input-method and search crash, modified system configuration, and temporarily removed the user's primary input method.

The real constraint arrived later: the user had moved a dictionary to another drive to protect system-disk space. Event logs eventually revealed the crash route, and the final solution preserved that storage choice while changing the input method used by search.

What this case leaves:

- technical plausibility is not the same as the user's real goal;
- access to system tools is not unlimited authorization;
- strong execution can make a wrong assumption more expensive;
- recover why the current configuration exists before destroying it.

It also exposed a participation boundary: analysis, search, self-correction, and memory writeback can happen without CBD. Behavior that resembles CBD is not evidence that CBD ran.

## 2. The best next version may contain less

A local personal workbench was built without CBD. It worked, tested well, and the Agent proposed more modules for the next version.

The user then said only:

> Use CBD for 0.2.

The second run recovered the current state, opened the Skill, copied external experience, and changed direction. Instead of adding review, archive, and history modules, it reduced capture friction and added exits for overdue work.

What this case leaves:

- CBD value may appear as stopping, reducing, delaying, or changing direction;
- the user should not need to write a process contract for the Agent;
- the clearest contribution claim is not “the output looks better,” but “this decision changed because of this evidence.”

The case does not prove the second version is universally better. Real use is still required.

## 3. Search can be trapped by its own theory

A product study searched for identity continuity, heartbeat, autonomous life, and virtual individuals. It missed a relevant desktop Agent because that product used consumer language such as private assistant, desk, memory, personality, and daily work.

What this case leaves:

- search both by internal theory and by the words users and makers actually use;
- run capability-first search and product-surface reverse search;
- “not the final form” does not mean “irrelevant neighbor”;
- “we did not find it” does not mean “it does not exist.”

## 4. A completed process is not a correct result

In a data workflow, three different mistakes were initially collapsed into success:

- a service code was treated as a carrier;
- a historical worksheet row was treated as a current-period omission;
- a `done` status was treated as proof of complete coverage.

What this case leaves:

- format validity is not business-semantic validity;
- historical evidence is not automatically in current scope;
- process completion, coverage completeness, semantic correctness, and user acceptance are different verification layers;
- a status field proves only what that field actually means.

## 5. Reading is not authorization

Projects often contain read guides, handoffs, backlogs, old role descriptions, and unresolved items.

What this case leaves:

- reading a file does not activate its tasks;
- unfinished does not mean currently authorized;
- historical roles do not remain valid merely because the text still exists;
- restore the current goal, repository state, project truth, permission, and replacement decisions before acting.

## 6. Automation can leave the user's judgment burden untouched

A system was described as mostly automated and requiring only approval. The user responsible for the result replied that reading and judging the report would still consume substantial time.

What this case leaves:

- automation rate is not the final value metric;
- the remaining approval step may hold most of the attention and responsibility cost;
- full reports should remain available as evidence, not become the default ticket the user must read;
- useful delivery may be: normal work completed, no action required, only one decision needs attention.

## 7. Stored text becomes memory only when it changes a later run

An Agent can say “I remember,” write a note, or preserve a document. None of these alone proves functional memory.

What this case leaves:

- durable authority should change future default behavior;
- unfinished intentions should survive the end of a turn;
- transient emotion should not automatically become identity;
- memory needs a recall cue, evidence pointer, and revision or retirement path;
- “remembered” is proven later, when the user does not need to repeat the same fact.

---

# The recurring epistemic boundary

Before acting, distinguish:

```text
what is directly supported
what is inferred
what may be misunderstood
what is unknown but decision-changing
what is unknown and unnecessary to know
```

This does not replace Copy, local reality, execution, verification, distillation, or future return.

It prevents a narrower failure:

> building a coherent action on top of a misunderstanding that was never admitted as an assumption.

# Participation evidence

Do not attribute ordinary good behavior to CBD merely because it resembles CBD.

A defensible contribution claim should identify at least one traceable link:

```text
CBD or Skill entry
→ recovered fact, opened reference, guard, or judgment
→ observable decision change
→ action, refusal, delay, or stop
→ result and verification
```

Without that chain, say only that the behavior was CBD-like, not CBD-caused.

# What not to copy from these cases

Do not turn case-specific details into universal rules:

- one UI layout;
- one retry threshold;
- one report length;
- one review period;
- one product recommendation;
- one host architecture;
- one customer's business vocabulary.

Copy the reason, boundary, and evidence pattern. Adapt the implementation locally.