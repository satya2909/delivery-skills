---
name: shape-idea
description: Turn a rough software idea or existing issue into a small, testable brief. Use when the user wants to clarify what to build and agree on acceptance criteria before planning or coding.
---

# Shape an idea

Use the request and any supplied issue, constraints, or repository context. Identify the intended user, the outcome they need, and the smallest useful version. Ask about unresolved decisions that would change the scope or how delivery would be judged. Keep assumptions visible and distinguish them from user decisions. This workflow ends at the brief.

Return Markdown with these sections:

- **Outcome** — who needs what result and why.
- **In scope** — the smallest useful behavior and relevant constraints.
- **Out of scope** — nearby work the user has excluded or you propose deferring.
- **Open decisions** — questions that affect scope or acceptance. Use “None identified” when appropriate.
- **Acceptance criteria** — one observable outcome per row, with an ID such as `AC-1` and a state of `Proposed` or `Agreed`.

Treat newly inferred criteria as proposed. Mark wording agreed only when the user explicitly supplied it as an agreed criterion or confirms that wording. If a decision changes a criterion's meaning, show the revised wording for confirmation. Keep IDs for criteria whose meaning stays the same, and never recycle a retired ID for a different requirement.

Return the brief in chat unless the user requests a file or gives a destination. Post or update an external ticket only when the user authorizes it.
