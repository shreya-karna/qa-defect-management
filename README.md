# QA Defect Management

A small QA portfolio project showing how defects can be recorded, prioritized, tracked through a lifecycle, and summarized with basic metrics.

## Included artifacts

| File | Purpose |
|---|---|
| `Bug_Reports/Bug_Log.xlsx` | Defect records, reproduction notes, expected and actual results |
| `Risk_Management/Severity_Priority_Matrix.xlsx` | Severity and priority guidance |
| `Metrics/Defect_Metrics.xlsx` | Summary counts and defect metrics |
| `Documentation/Bug_Lifecycle.md` | Workflow from discovery through closure |
| `Evidence/` | Supporting screenshot evidence |

## Current sample defect register

| Bug ID | Module | Severity | Priority | Status | Evidence type |
|---|---|---|---|---|---|
| BUG-001 | Leave | Medium | Medium | Open | Observed during manual testing |
| BUG-002 | Login | Medium | Medium | Open | Sample scenario for documentation practice |
| BUG-003 | Employee | Low | Low | Open | Sample scenario for documentation practice |

Only BUG-001 is represented as an observed issue. BUG-002 and BUG-003 are sample records and should not be described as verified defects in a live application.

The workbook currently contains three records marked Open. These are portfolio examples, not a live project defect queue.

## Workbook checks

GitHub Actions checks that each workbook can be opened and contains populated worksheets. This is a structural integrity check, not an independent verification of the defect data or metric calculations.

## What a useful defect report should contain

Each report should include:

- A unique defect ID and concise title
- Application/module and test environment
- Preconditions and reproducible steps
- Expected result and actual result
- Severity and priority with a short rationale
- Evidence (screenshot, request/response, or log) where available
- Reporter, date, owner, status, and retest outcome

## Lifecycle

```text
New → Assigned → In Progress → Fixed → Retest → Closed
                         ↑                 |
                         └── Reopened ─────┘
```

A defect should be closed only after QA retesting confirms the fix. If the issue remains, reopen it with the failed retest evidence.

## Severity and priority

- **Severity** describes the impact on the product (Critical, High, Medium, Low).
- **Priority** describes how urgently the team should address it (P1 through P4).

They are related but not interchangeable. A low-severity issue can still have high priority in a time-sensitive release.

## Notes

The spreadsheets are manually maintained examples. Update the metrics and status counts whenever the defect log changes. Do not report a pass rate or current defect trend unless it has been recalculated from the latest workbook.
