# Contributing an Eval or a CBD Variant

CBD gets stronger when users publish what changed after they used it. A clean
success, a failed first pass, a host adaptation, and a variant that eventually
replaces the base seed can all be useful contributions.

## Choose a contribution shape

- **Eval**: a reproducible case showing a task, the materials available to the
  agent, one or more runs, a rubric or acceptance rule, and an honest result.
- **Variant**: an adapted CBD for a particular host, workflow, or kind of work.
  Explain which base assumption changed and what real behavior justified it.
- **Correction**: evidence that narrows, contradicts, or retires a conclusion
  already in the repository.

## Work in your own branch

Fork this repository, then create a branch with one of these forms:

```text
eval/<short-case-name>
variant/<host-or-workflow-name>
correction/<short-claim-name>
```

Open a pull request when the materials are ready. A variant does not need to
look like the base CBD. Its job is to make the changed conditions and the
evidence visible.

## Minimum Eval packet

Place a new case under `evals/cases/<case-id>/` and its results under
`evals/runs/<case-id>/`. Include:

1. The task and success condition.
2. What the agent could read or use.
3. The run prompt or an accurate reconstruction of it.
4. Outputs, implementation artifacts, or a clear link between them.
5. A rubric, test, or other reality check.
6. What changed after the run: confirmed, inferred, and still unknown.

Keep a failed run when it explains a later correction. Do not turn a summary
into evidence that the underlying materials cannot support.

## Minimal-prompt replaceability

Whenever a contribution claims that CBD improves a task, preserve at least three
comparisons when practical:

1. the base model or host default behavior;
2. the same model with one short reminder, such as “inspect existing work and verify assumptions before acting”;
3. the current CBD or variant.

Keep the task, model, visible context, permissions, and resource limits as stable as
possible. Record final acceptance, total tokens or cost, completion rounds, user
corrections, rework, and wrong-path execution instead of comparing only how impressive
the first response looks.

If one short reminder reliably replaces a CBD rule, simplify, downgrade, or delete that
rule. A rule does not deserve permanence merely because it came from CBD.

## CBD must run CBD on itself

A change to the base seed or a proposed new rule should answer:

- Why did the old judgment fail?
- What was removed or downgraded?
- What was retained, and why?
- Which reality evidence supports the change?
- What future evidence would narrow or retire it again?

Version numbers, rule counts, and document length are not evidence of progress. A CBD
that only adds and never retires will eventually become the process pile it was built
to resist.

## Privacy and safety

Before opening a pull request, remove credentials, personal names, private
URLs, machine paths, customer data, internal host configuration, and anything
you lack permission to publish. Replace them with stable placeholders and
explain the replacement only when it matters to reproduce the result.

When full raw material cannot be public, publish a faithful redacted packet and
mark the limit clearly. Reproducibility is valuable; honesty about what cannot
be reproduced matters more.
