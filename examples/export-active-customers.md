# Example · Export active customers

This example uses a fictional repository and illustrative check results.

## Shape the idea

**Input** · “Ops needs to download active customers as a spreadsheet.”

After confirming scope with the user, the skill produces this brief.

- **Outcome** · Ops staff can download a customer CSV from the Customers page.
- **In scope** · An on-demand download respecting the existing export permission.
- **Out of scope** · Scheduled exports and custom columns.
- **Open decisions** · None identified after confirmation.

| ID | Acceptance criterion | State |
|---|---|---|
| AC-1 | The CSV contains active customers only, with `name`, `email`, and `status` columns. | Agreed |
| AC-2 | Users without export permission cannot download the CSV, including through a direct request. | Agreed |
| AC-3 | With no active customers, the CSV still downloads and contains the header row only. | Agreed |

## Plan the work

**Input** · The agreed brief and application checkout.

- **First slice** · Add a CSV response to the Customers feature. Start by inspecting the existing customer query and permission helper.
- **Steps** · Implement the response and test mixed active and inactive customers (AC-1). Apply and test the server-side export permission, then connect the Customers page action (AC-2). Check that the Customers page downloads a header-only CSV with an empty customer list (AC-3).
- **Dependencies and blockers** · The page action requires the endpoint. The permission helper needs to be connected before the feature is ready for ops.

## Hand off unfinished work

**Input** · The brief, branch, working diff, and observed results from the first session.

- **Goal and reference** · Deliver the active-customer CSV described by AC-1 through AC-3. Branch `customer-export`, with uncommitted changes.
- **Changes** · Added the export endpoint using the existing customer query.
- **Completed** · The API now writes CSV headers and filters the response to active customers.
- **Remaining** · Apply the permission guard (AC-2), add the page action, and verify the empty-state download (AC-3).
- **Checks** · `npm test -- customer-export` passed the filter and header-only API cases on the first session's working tree. Browser checks have yet to run.
- **Blockers** · None identified.
- **Next action** · Add the export permission check to the endpoint and test a direct request from a user without permission.

## Verify delivery

**Input** · The original acceptance criteria and the later working diff, which includes the page action. The endpoint still needs its permission guard.

**Reviewed change** · Uncommitted `customer-export` working tree.

| ID | Acceptance criterion | Result | Evidence and remaining action |
|---|---|---|---|
| AC-1 | The CSV contains active customers only, with `name`, `email`, and `status` columns. | Supported | `src/customers/export.js:14–28` filters active customers and writes the requested columns. A filter test passed on the reviewed tree. |
| AC-2 | Users without export permission cannot download the CSV, including through a direct request. | Gap found | An unauthorized direct request returned a CSV with HTTP 200 on the reviewed tree. Add the permission guard and rerun the test. |
| AC-3 | With no active customers, the CSV still downloads and contains the header row only. | Unverified | An earlier API check passed. Browser execution was unavailable for the current tree. Check the download through the page with no active customers. |

**Checks run** · `npm test -- customer-export` passed the filter case and failed the unauthorized-request assertion on the reviewed tree. The earlier API result supports the server response at that earlier point. The current browser download is still unverified.

**Delivery update** · The active-only CSV is implemented and covered by a passing API test. Permission enforcement is still open, and the empty-state download needs a browser check before handoff to ops.
