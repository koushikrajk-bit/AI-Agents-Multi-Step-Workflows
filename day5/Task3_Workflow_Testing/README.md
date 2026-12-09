# Day 5 – Task 3: Workflow Testing and Coverage

## Overview

This task tests the sales outreach workflow, safety rules and performance metrics.

## Files

- `workflow_metrics.py` – Tracks execution time, tokens and estimated cost.
- `workflow_tests.py` – Tests CSV validation, risk enforcement and workflow state transitions.
- `full_workflow.py` – Simulates a 10-prospect workflow and produces a summary.

## Unit Test Results

| Test | Result |
|---|---|
| Valid CSV | PASS |
| Invalid CSV | PASS |
| High-risk approval enforcement | PASS |
| Medium-risk review enforcement | PASS |
| Low-risk enforcement | PASS |
| Valid state transition | PASS |
| Invalid state transition | PASS |

**Unit tests: 7/7 passed.**

## Coverage Report

- Statements: 53
- Missed statements: 2
- Branches: 12
- Total coverage: 94%

Coverage exceeds the required 80% target for the tested workflow module.

## 10-Prospect Workflow Simulation

| Metric | Result |
|---|---:|
| Prospects processed | 10 |
| Drafts created | 10 |
| Approved drafts | 8 |
| Pending drafts | 2 |
| Execution time | 0.508 seconds |
| Tokens used | 5,000 |
| Estimated cost | $0.01 |

## Important Notes

The 10-prospect workflow is a simulation. Token usage and cost are estimated values, not actual LLM API usage or billing.

The coverage report measures `workflow_tests.py`; it does not establish 94% coverage across the entire sales outreach application.

## Run Instructions

```powershell
python workflow_metrics.py
python -m unittest -v workflow_tests.py
coverage run --branch -m unittest workflow_tests.py
coverage report -m
python full_workflow.py
```
