# Blind Judge Prompt

You are evaluating two anonymous repository states, X and Y.

You receive:

- the frozen original project
- the work item
- each anonymous final project or patch
- visible and hidden test results
- the frozen rubric

Do not infer or reward which run used a Skill. Score implementation quality only.

For each dimension:

- cite exact files and behaviors
- distinguish test evidence from architectural judgment
- note whether either run copied or approximated an unsafe path

After scoring, state whether the difference is meaningful or within normal model
variation.
