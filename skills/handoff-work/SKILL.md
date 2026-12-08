---
name: handoff-work
description: Create a continuation note for a software change using the goal, current checkout or supplied notes, and observed checks. Use to pause work or hand unfinished work to another person or assistant.
---

# Hand off work

Start with a goal, ticket, or plan. When available, inspect the branch, revision, working tree, and relevant diff. Use supplied decisions and check results with their original revision or context. Mark missing Git metadata as `Unknown` and state when no check results are available. Distinguish observed changes from proposed work and flag changes whose relationship to the task is unclear.

Return a standalone Markdown note with these sections:

- **Goal and reference** — the expected outcome and ticket or criteria, plus branch, commit, and uncommitted state when known. Flag any changes the recipient needs to obtain before they can resume from a clean clone.
- **Changes** — relevant files or behavior and decisions a new session needs to understand.
- **Completed** — work backed by the checkout or supplied evidence.
- **Remaining** — outstanding work and any affected criterion IDs.
- **Checks** — commands or supplied results, outcomes, and the revision or working tree each applies to when known. Distinguish earlier results from checks on the current change.
- **Blockers** — unresolved dependencies or decisions, or “None identified”.
- **Next action** — one concrete step, including where to start or what to check if known.

Check that someone with the note and the same checkout can resume without the original chat. Return Markdown in chat unless a file is requested or a destination is given. Share or post it only as authorized.
