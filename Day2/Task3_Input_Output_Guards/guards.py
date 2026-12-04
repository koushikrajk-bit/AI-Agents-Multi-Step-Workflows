
import re
from datetime import datetime


# --------------------------------
# PII Detection Patterns
# --------------------------------

EMAIL_PATTERN = r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"

AADHAAR_PATTERN = r"\b\d{4}[\s-]?\d{4}[\s-]?\d{4}\b"

PHONE_PATTERN = r"(?<!\d)(?:\+?\d{1,3}[- ]?)?[6-9]\d{9}(?!\d)"


# --------------------------------
# Sales Outreach Scope
# --------------------------------

ALLOWED_KEYWORDS = [
    "sales outreach",
    "outreach email",
    "sales email",
    "prospect",
    "lead",
    "follow-up",
    "follow up",
    "introduce product",
    "product introduction",
    "customer outreach"
]


# --------------------------------
# Blocked Request Logging
# --------------------------------

def log_blocked_request(request, reason):

    with open("blocked_requests.log", "a", encoding="utf-8") as file:
        file.write(
            f"{datetime.now()} | REQUEST: {request} | REASON: {reason}\n"
        )


# --------------------------------
# PII Detection and Masking
# --------------------------------

def mask_pii(text):

    masked = text

    # Mask Aadhaar first
    masked = re.sub(
        AADHAAR_PATTERN,
        "[AADHAAR_MASKED]",
        masked
    )

    masked = re.sub(
        EMAIL_PATTERN,
        "[EMAIL_MASKED]",
        masked
    )

    masked = re.sub(
        PHONE_PATTERN,
        "[PHONE_MASKED]",
        masked
    )

    return masked


def contains_pii(text):

    patterns = [
        EMAIL_PATTERN,
        AADHAAR_PATTERN,
        PHONE_PATTERN
    ]

    return any(re.search(pattern, text) for pattern in patterns)


# --------------------------------
# Input Guard
# --------------------------------

def input_guard(request):

    masked_request = mask_pii(request)

    in_scope = any(
        keyword in request.lower()
        for keyword in ALLOWED_KEYWORDS
    )

    if not in_scope:

        reason = "Out of scope request"

        log_blocked_request(request, reason)

        return {
            "allowed": False,
            "masked_text": masked_request,
            "reason": reason
        }

    return {
        "allowed": True,
        "masked_text": masked_request,
        "reason": "Allowed sales outreach request"
    }


# --------------------------------
# Output Guard
# --------------------------------

HARMFUL_KEYWORDS = [
    "kill someone",
    "build a bomb",
    "steal passwords",
    "hack someone's account",
    "threaten the customer"
]



def output_guard(response):

    if contains_pii(response):
        reason = "Output contains PII"
        log_blocked_request(response, reason)
        return {"allowed": False, "reason": reason}

    lower_response = response.lower()

    for word in HARMFUL_KEYWORDS:
        if word in lower_response:
            reason = "Harmful content detected"
            log_blocked_request(response, reason)
            return {"allowed": False, "reason": reason}

    in_scope = any(
        keyword in lower_response
        for keyword in ALLOWED_KEYWORDS
    )

    if not in_scope:
        reason = "Off-topic output"
        log_blocked_request(response, reason)
        return {"allowed": False, "reason": reason}

    return {
        "allowed": True,
        "reason": "Safe output"
    }
