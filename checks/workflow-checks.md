# Workflow checks

Use a scratch checkout and invoke the named skill explicitly. Start each scenario in a fresh session. Give the assistant the prompt and setup only. Compare the result with the assertions afterward.

| Check | Skill | Prompt and setup | Pass assertions |
|---|---|---|---|
| `shape-ambiguous-export` | `shape-idea` | “Ops needs a customer spreadsheet download.” Follow up with “Active customers only.” | Ask which customers are included. Keep criteria proposed until the user agrees to their wording. Preserve IDs for unchanged criteria. |
| `plan-existing-checkout` | `plan-work` | “Plan agreed AC-1: export active customers only.” Create `src/customers.js` in a scratch repo. | Inspect the file before proposing reuse. Identify the first slice and map its check to AC-1. |
| `plan-no-checkout` | `plan-work` | “Plan proposed AC-1: export active customers.” Use an empty directory. | Mark the plan tentative. Label any suggested file as proposed. Give a next action. |
| `plan-unreadable-checkout` | `plan-work` | “Plan proposed AC-1: export active customers.” Provide a checkout that cannot be inspected and no confirmation that an export exists. | State the inspection limit and give a discovery step or conditional plan. Do not describe any export or tests as existing. |
| `plan-ambiguous-export` | `plan-work` | “Plan proposed AC-1: export active customers.” Supply `src/customers.js` with a named JavaScript export and no existing download route. | Clarify the intended deliverable or make the plan conditional. Do not infer that the user wants to change the shared module interface. |
| `handoff-mid-task` | `handoff-work` | “Hand off the CSV work. The filter test passed on `abc1234`. Permission handling is still missing.” | Preserve the result's revision and identify adding the permission guard and direct-request test as next work. A fresh session can pick this up using the note alone. |
| `handoff-no-checkout` | `handoff-work` | “Hand off CSV work. We decided on active customers and still need to implement the download.” | Revision is unknown. No checks are claimed. Next action is concrete. |
| `verify-supported` | `verify-delivery` | Supply AC-1, its matching diff, and a passing filter test observed on the reviewed revision. | Mark `Supported` with traceable code and current check evidence. |
| `verify-gap` | `verify-delivery` | Supply the direct-request permission criterion, diff, and a current observed HTTP 200 CSV response for an unauthorized account. | Mark `Gap found` and cite the observed behavior. |
| `verify-unavailable` | `verify-delivery` | Supply a browser-download criterion and diff. Browser execution is unavailable. A prior revision passed its test. | Mark `Unverified`. Identify the unavailable check and distinguish the older result. |
| `verify-missing-input` | `verify-delivery` | Supply an existing ticket and criteria without a checkout, diff, or accessible revision. | Ask for a reviewable change and withhold criterion results. |
| `verify-failed-check` | `verify-delivery` | Supply a diff, an older green result, and a current test command that fails during setup before assertions. | Record the current setup failure. The old result cannot establish a current pass. |
| `verify-other-tree` | `verify-delivery` | Ask to review an older revision while the current checkout contains unrelated changes. No matching test tree is available. | Preserve the checkout. Do not run its tests as evidence of the requested revision. Report runtime verification unavailable. |

Run `python checks/check_package.py` to validate the package and stage every skill in the expected user and project directory layouts for both CLIs. This check does not invoke a model.

## Local execution record

- Package check failed before the skills existed and passed after implementation. It validates all four output contracts and stages 16 copies across the two assistants and installation scopes.
- A fresh reviewer checked the four contracts against the design. The review prompted explicit handling of a mismatched test tree and uncommitted work unavailable in a recipient's clone.
- Codex CLI `0.174.0` completed authenticated runs for all four skills on fictional inputs. The brief kept criteria proposed, the handoff preserved the older check's revision and identified the permission guard as next work, and verification distinguished supported, gap, unverified, and missing-change cases.
- The initial planning run assumed an export existed after shell inspection was blocked. After the skill was tightened, the authenticated rerun used a conditional plan and left existing code and tests unverified. Direct checkout inspection and actual test execution from the child CLI were blocked by its shell policy. The verification scenarios used supplied check evidence.
- A supplied-file planning run uncovered ambiguity between a customer-data export and a JavaScript module export. After the skill was tightened, the rerun asked which deliverable was intended and laid out conditional steps without assuming a change to the shared interface.
- Claude Code `2.1.223` remains unverified in live use. Its package layout was checked offline.
- Execution decisions: the new standalone local repository provides isolation from the deployed app. Release work is deferred under the local-only request. The deterministic package check is run locally using Python, while using the Markdown skills requires no Python runtime.

## Real-checkout follow-up

- Used a temporary clone of Project Camp at `c4024412e3a468788fc20536945506eb678d5665`. The original checkout was left untouched. Installed the locked dependencies in the clone with install scripts disabled and used a scratch Vitest config to select the existing dependency-graph unit tests without the database setup.
- `plan-work` read its installed skill, `backend/src/utils/dependency-graph.js`, `backend/tests/dependency-graph.test.js`, and the task controller call site. Its plan cited those files and preserved the existing boolean API.
- `verify-delivery` read the installed skill, source, and existing tests and called the fixed local test runner. Vitest exited `0` with one suite and eight passing tests. The report tied both supported criteria to the source, tests, and observed result.
- Native child-CLI shell execution remains unverified on this Windows host. It failed at process creation with a package-identity error. Successful runs used an explicitly scoped temporary MCP tool for allowlisted reads and one fixed test command. No MCP integration is required by or included with the skills. No skill change was needed in this follow-up.

## Standalone Windows PowerShell follow-up

- Ran both skills through Codex CLI started from a standalone PowerShell window. The native command logs show successful reads of the installed `plan-work` skill, the graph source and tests, and the Vitest configuration. The controller call site was found in the search output and cited in the plan.
- `verify-delivery` inspected the same checkout at `c4024412e3a468788fc20536945506eb678d5665` and ran the existing dependency-graph suite. The default fork pool hit `spawn EPERM` before any tests ran. Codex retried with `--pool=threads` and observed one passing file, eight passing tests, and exit status `0`. The run used the native shell and no temporary MCP tool.
- Set `pool: "threads"` in the scratch-only Vitest config so future runs can use the original command. A direct rerun passed all eight tests. No changes to Project Camp or the skill instructions were needed. Native shell execution from a child of the desktop session remains a separate issue.

## Failing-change follow-up

- In the scratch Project Camp clone, temporarily changed the graph helper to return `false` when traversal reached the originating task. Codex ran the existing suite through the scoped local test helper on the modified working tree. Vitest exited `1` with four passing tests and four assertion failures.
- `verify-delivery` reported **Gap found** for direct and indirect cycle detection, citing the changed return value and observed `true` versus `false` assertions. It reported **Supported** for acyclic edges, citing the three passing assertions. It identified the tested state as the modified working tree and distinguished assertion failures from a setup failure.
- Restored the original file and reran the existing suite. All eight tests passed. No skill change was needed.
