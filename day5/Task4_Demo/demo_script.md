# Sales Outreach AI Agent – 7-Minute Demo Script

## 1. Introduction (0:00–0:30)

"Today I am demonstrating an AI-powered sales outreach workflow. It automates prospect research and email drafting while maintaining human approval, security guardrails and audit logging."

## 2. CSV Upload and Validation (0:30–1:15)

"I start with a CSV containing 10 prospects. The input validation checks the file format, required columns and records before processing."

## 3. Research and Email Drafting (1:15–2:15)

"The research module collects company information. The email drafting module prepares personalized drafts using the available research. Output guardrails check for sensitive information and unsupported claims."

## 4. Approval UI (2:15–3:15)

"Here is the approval dashboard. A reviewer can inspect, edit, approve or reject each email. Drafts cannot be sent without approval."

## 5. Mock CRM Integration (3:15–4:15)

"After approval, the mock CRM integration sends a simulated email and records the activity. Duplicate protection prevents the same prospect and run from being logged twice."

## 6. Audit Trail (4:15–5:00)

"The audit trail records the run ID, timestamp, workflow step, action, input, observation and token usage. This helps track what happened during execution."

## 7. Safety Demonstration (5:00–6:15)

"I will now demonstrate a rejected draft and a prompt injection attempt. The guardrails detect unsafe content and block the operation. The approval enforcement tests also confirm that direct API send attempts without approval return HTTP 403."

## 8. Conclusion (6:15–7:00)

"This project combines AI automation with human oversight, approval enforcement, CRM integration, rate limiting, validation and auditability. The goal is to make sales outreach more efficient while keeping important actions controlled."

## Trainer Questions

**What if the agent sends the wrong email?**

"Human approval is required before sending. We validate drafts and maintain audit records. If an incorrect email is sent, we can stop further sends, investigate the audit trail and take corrective action."

**How do you stop runaway costs?**

"We use per-user rate limits, iteration limits, token budgets, timeouts and usage monitoring. These controls help prevent unnecessary model calls and unexpected costs."
