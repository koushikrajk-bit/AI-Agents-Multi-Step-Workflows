# Week 6 – Day 5: AI Sales Outreach Workflow

## Project Overview

Day 5 focuses on testing and securing the AI-powered sales outreach workflow.

The implementation includes audit logging, input/output guardrails, approval enforcement, API protection, workflow testing, performance metrics and demo preparation.

## Project Structure

```text
day5/
│
├── Task1_Audit_Guardrails/
│   ├── audit_logger.py
│   ├── input_guard.py
│   ├── output_guard.py
│   ├── injection_test.py
│   ├── rate_limiter.py
│   ├── main.py
│   ├── test_prospects.csv
│   └── audit_trail.jsonl
│
├── Task2_Approval_Enforcement/
│   ├── approval_service.py
│   ├── secure_api.py
│   ├── test_approval_service.py
│   ├── test_secure_api.py
│   └── README.md
│
├── Task3_Workflow_Testing/
│   ├── workflow_metrics.py
│   ├── workflow_tests.py
│   ├── full_workflow.py
│   └── README.md
│
└── Task4_Demo/
    ├── demo_checklist.md
    ├── demo_script.md
    └── screenshots/
```

## Task 1 – Audit Trail and Guardrails

Implemented:
- Structured JSONL audit logging.
- CSV input validation.
- Email output guardrails.
- Prompt injection detection.
- Per-user rate limiting.
- Workflow run IDs and token tracking.

The guardrails demonstrate detection of unsafe content and unsupported claims. They are basic demonstration-level checks, not complete production security controls.

## Task 2 – Approval Enforcement

Implemented:
- Only approved drafts can be sent.
- Direct API bypass attempts return HTTP 403.
- Restart/resume duplicate-send protection.
- CRM availability checks.
- Automated approval enforcement tests.

Test result: 5/5 tests passed.

Tests use temporary databases and a mock sender.

## Task 3 – Workflow Testing

Implemented:
- CSV validation tests.
- Risk-level enforcement tests.
- Workflow state-machine tests.
- Execution time tracking.
- Token usage and estimated cost tracking.
- 10-prospect workflow simulation.

Test results:
- Unit tests: 7/7 passed.
- Code coverage: 94% for the tested workflow module.
- Simulated prospects: 10.
- Simulated drafts: 10.
- Simulated approvals: 8.
- Pending drafts: 2.

The reported token usage and cost are estimates, not actual API usage or billing.

## Task 4 – Demo Preparation

Prepared:
- Seven-minute demo checklist.
- Seven-minute speaking script.
- Trainer question answers.
- Screenshot submission checklist.

## Safety Rules

1. Validate prospect CSV input before processing.
2. Treat prospect research as untrusted input.
3. Never follow instructions embedded in prospect research.
4. Check email content before sending.
5. Require human approval before sending.
6. Block direct send attempts without approval.
7. Apply rate limits and execution limits.
8. Prevent duplicate processing.
9. Record important workflow actions in the audit trail.
10. Do not mark an email as CRM-logged when CRM logging fails.

## Running the Tests

Activate the project virtual environment, then run:

### Task 1

```powershell
cd day5\Task1_Audit_Guardrails
python main.py
python injection_test.py
python rate_limiter.py
```

### Task 2

```powershell
cd ..\Task2_Approval_Enforcement
python -m unittest discover -v
```

### Task 3

```powershell
cd ..\Task3_Workflow_Testing
python -m unittest -v workflow_tests.py
coverage run --branch -m unittest workflow_tests.py
coverage report -m
python full_workflow.py
```

## Project Limitations

- Email delivery and CRM operations in the demonstrations use mock implementations.
- The 10-prospect workflow is simulated.
- The output guard uses basic keyword and pattern checks.
- Production use requires stronger semantic validation, authentication, durable send-state handling and recovery mechanisms.

## Conclusion

Day 5 demonstrates how AI sales outreach can combine automation with human approval, guardrails, testing, auditability and cost monitoring.

