---
name: plan-work
description: Turn a software brief or ticket with acceptance criteria into an ordered implementation plan. Use when deciding what to build first, what it depends on, and how to check the work.
---

# Plan the work

Use the brief, ticket, or supplied criteria directly. Ask for missing criteria when their absence would make the plan speculative. Label plans against proposed criteria as tentative. Preserve existing IDs and wording. If the criteria have no IDs, assign local IDs in their original order and keep the text intact.

If a term has multiple plausible meanings that would change the deliverable, ask which outcome the user intends or describe the plan conditionally. For example, a named JavaScript export in the checkout does not establish that a request to export customer records refers to that module interface. Avoid changing a shared interface based on that ambiguity.

If a checkout is available, read the relevant repository instructions and inspect the code and test entry points before naming existing files or proposing reuse. If the checkout is missing or inspection fails, state that limitation and use a discovery step or a conditional plan. Refer to an export, component, helper, or test as existing only if you inspected it or the user explicitly confirmed it. Order work around the smallest useful slice and its checks. Flag scope changes for user confirmation before treating them as agreed work.

Return Markdown with these sections:

- **First slice** — the first useful outcome and the first concrete action.
- **Steps** — ordered actions, criterion IDs, and the check for each step. Name inspected paths when useful and distinguish any new paths you propose.
- **Dependencies and blockers** — decisions, dependencies, and prerequisites that affect execution. Use “None identified” when appropriate.

Match detail to the size of the task. Return the plan in chat unless a file is requested or a destination is given. Leave implementation and external updates for an explicit request.
