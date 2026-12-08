# Delivery Skills

Four reusable workflows for taking a software idea through planning, handoff, and evidence-based review in a coding assistant.

| Skill | Use it when you need to |
|---|---|
| [`shape-idea`](skills/shape-idea/SKILL.md) | Turn an idea into a brief with testable, agreed criteria. |
| [`plan-work`](skills/plan-work/SKILL.md) | Pick a first deliverable and plan how to build and check it. |
| [`handoff-work`](skills/handoff-work/SKILL.md) | Resume unfinished work in a fresh chat or share it with a teammate. |
| [`verify-delivery`](skills/verify-delivery/SKILL.md) | Compare a ticket with a change and document evidence and remaining checks. |

## Install from this checkout

Copy the entire directory for each skill you want from `skills/` into the appropriate destination. For example, a Codex project install of `shape-idea` places its entry point at `.agents/skills/shape-idea/SKILL.md` in the project you want to work on.

| Assistant | All your projects | Current repository | Example invocation |
|---|---|---|---|
| Codex CLI | `~/.agents/skills/` | `.agents/skills/` | `$shape-idea Ops needs a customer CSV.` |
| Claude Code CLI | `~/.claude/skills/` | `.claude/skills/` | `/shape-idea Ops needs a customer CSV.` |

Start a fresh session from the target project after copying. Use your existing assistant account and repository permissions. Your assistant's usage limits and your organization's settings still apply. Delivery Skills requires no separate service or API key. [Installation reference](https://developers.openai.com/api/reference/cli) · [Claude Code skills](https://code.claude.com/docs/en/skills)

For a shared project, commit the chosen skill directories from the same version to your team's repository. If teammates use different assistants, include the directories for both clients. Share the resulting Markdown through the issues, PRs, or docs you already use. Each teammate uses their existing assistant access.

## Try the workflow

Start with `shape-idea`, agree on the criteria, and give that brief to `plan-work`. After coding, use `handoff-work` to transfer context and `verify-delivery` to check the change against the brief. Each skill also works on its own. For example, give `verify-delivery` an existing issue and a local diff.

[Worked example · Export active customers](examples/export-active-customers.md) · [Workflow checks](checks/workflow-checks.md)
