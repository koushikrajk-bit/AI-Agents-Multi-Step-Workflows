# Day 5 – Task 4: Sales Outreach Agent Demo

## 7-Minute Demo Checklist

### 1. Introduction (30 seconds)
- Explain the AI sales outreach workflow.
- Explain the approval and safety controls.

### 2. Upload CSV (45 seconds)
- Show the 10-prospect CSV file.
- Demonstrate CSV input validation.

### 3. Research and Email Drafting (1 minute)
- Show company research results.
- Show generated email drafts.
- Explain grounding and output validation.

### 4. Approval UI (1 minute)
- Open the Flask approval dashboard.
- Show pending email drafts.
- Edit an email if needed.

### 5. Approve and CRM Logging (1 minute)
- Approve a draft.
- Run the mock CRM integration.
- Show the CRM activity record.
- Demonstrate duplicate-send protection.

### 6. Audit Trail (1 minute)
- Show the audit log.
- Explain run IDs, actions and observations.

### 7. Safety Demonstration (1 minute)
- Show a rejected draft.
- Demonstrate blocked prompt injection.
- Show the output guard blocking a phone number.

### 8. Conclusion (45 seconds)
- Summarize workflow automation.
- Explain approval enforcement.
- Explain auditability and safety controls.

## Trainer Questions

### Q1. What if the agent sends the wrong email?

The workflow requires human approval before sending. Drafts are validated, and unapproved drafts are blocked. Audit records help investigate actions. If an incorrect email is sent, the team can stop further sends, investigate and take corrective action.

### Q2. How do you stop runaway costs?

- Set per-user rate limits.
- Limit agent iterations.
- Set token and API budgets.
- Use timeouts and retries carefully.
- Monitor token usage and estimated costs.
- Require approval for sensitive actions.

## Submission Checklist

- [ ] Demo completed.
- [ ] Rejected draft demonstrated.
- [ ] Prompt injection blocked.
- [ ] Audit trail demonstrated.
- [ ] Screenshots saved.
- [ ] README updated.
- [ ] Final GitHub push completed.
- [ ] Repository link submitted to trainer.
