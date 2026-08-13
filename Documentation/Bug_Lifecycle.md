# Bug Lifecycle

## Overview

The bug lifecycle describes the stages a defect goes through from identification to closure.

## Bug Lifecycle Flow

New → Assigned → In Progress → Fixed → Retest → Closed

If the defect is not fixed during retesting:

Retest → Reopened → In Progress → Fixed → Retest

## Bug Statuses

| Status | Description |
|---|---|
| New | Defect has been identified and reported |
| Assigned | Defect has been assigned to a developer or responsible team |
| In Progress | Defect is currently being investigated or fixed |
| Fixed | Developer has completed the fix |
| Retest | QA is verifying the fix |
| Reopened | Defect still exists after retesting |
| Closed | Defect has been successfully fixed and verified |

## Severity vs Priority

### Severity

Severity describes the impact of a defect on the application.

Examples:

- Critical — Application or critical functionality is unavailable
- High — Major functionality is significantly affected
- Medium — Important functionality is affected
- Low — Minor functional or UI issue

### Priority

Priority describes how quickly the defect should be addressed.

Examples:

- P1 — Urgent
- P2 — High
- P3 — Medium
- P4 — Low

## QA Workflow

1. Tester identifies a defect.
2. Tester reproduces the issue.
3. Tester documents the defect.
4. Defect is assigned a severity and priority.
5. Defect is assigned for investigation.
6. Developer fixes the issue.
7. QA retests the defect.
8. If fixed, the defect is closed.
9. If not fixed, the defect is reopened.