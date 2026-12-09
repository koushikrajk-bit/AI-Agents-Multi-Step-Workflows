# Day 5 – Task 2: Approval Enforcement

## Overview

This task implements approval enforcement for the sales outreach workflow.

## Implemented Safety Controls

1. **Approval required:** Only drafts with `APPROVED` status can be sent.
2. **API protection:** Direct send attempts for unapproved drafts return HTTP 403.
3. **Restart safety:** Previously sent drafts are not sent again.
4. **CRM availability:** If the CRM is unavailable, the email is not sent or marked as logged.
5. **Duplicate protection:** Existing CRM activity records prevent duplicate sends.

## Files

- `approval_service.py` – Checks approval, CRM availability and duplicate records.
- `secure_api.py` – Provides a protected Flask send endpoint.
- `test_approval_service.py` – Tests approval, restart safety and CRM failure.
- `test_secure_api.py` – Tests direct API bypass protection.

## Test Results

| Test | Result |
|---|---|
| Unapproved draft blocked | PASS |
| Approved draft sent | PASS |
| Restart/resume duplicate prevention | PASS |
| CRM unavailable safety | PASS |
| Direct API bypass returns 403 | PASS |

**Total: 5 tests passed.**

## Important Note

Tests use temporary SQLite databases and a mock email sender. They do not send real emails or modify the Day 4 database.

The implementation demonstrates approval and duplicate-send safeguards. Production deployment would also require authentication, authorization, durable send-state handling and recovery for failures between external email delivery and CRM logging.
