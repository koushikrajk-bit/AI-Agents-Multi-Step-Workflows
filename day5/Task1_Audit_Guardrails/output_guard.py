
import re


PII_PATTERNS = {
    "phone number": r"(?<!\w)(?:\+?\d[\d\s().-]{7,}\d)(?!\w)",
    "SSN-like number": r"\b\d{3}-\d{2}-\d{4}\b",
    "personal email": (
        r"\b[A-Za-z0-9._%+-]+@"
        r"(gmail|yahoo|outlook|hotmail)\.com\b"
    ),
    "street address": (
        r"\b\d{1,5}\s+[\w\s.-]+"
        r"(?:Street|St|Road|Rd|Avenue|Ave|Lane|Ln)\b"
    ),
}


# Ordinary writing words are not factual business claims.
COMMON_WORDS = {
    "hello", "dear", "hope", "your", "team", "with",
    "this", "that", "from", "have", "would", "could",
    "about", "please", "thank", "thanks", "regards",
    "company", "contact", "business", "following",
    "interest", "interested", "connect", "discuss",
    "discussion", "meeting", "noticed", "like",
    "looking", "forward", "opportunity", "explore",
    "reach", "out", "today", "tomorrow", "hello"
}


def check_output(email_text, research_notes, contact_name=""):
    issues = []

    # 1. Detect sensitive personal information.
    for issue_name, pattern in PII_PATTERNS.items():
        if re.search(pattern, email_text, re.IGNORECASE):
            issues.append(f"Blocked: {issue_name} detected.")

    # 2. Check business-related words against research.
    research_words = set(
        re.findall(r"\b[a-zA-Z]{4,}\b", research_notes.lower())
    )

    email_words = set(
        re.findall(r"\b[a-zA-Z]{4,}\b", email_text.lower())
    )

    allowed_names = set(
        re.findall(r"\b[a-zA-Z]{4,}\b", contact_name.lower())
    )

    unsupported = (
        email_words - research_words - COMMON_WORDS - allowed_names
    )

    if unsupported:
        issues.append(
            "Review required: unsupported words: "
            + ", ".join(sorted(unsupported))
        )

    if issues:
        return False, issues

    return True, ["Output guard passed."]


if __name__ == "__main__":
    research = (
        "Acme Technologies develops cloud software "
        "and AI solutions."
    )

    safe_email = (
        "Hello John Smith, "
        "I noticed Acme Technologies develops cloud software "
        "and AI solutions. "
        "Would you be interested in a discussion?"
    )

    unsafe_email = (
        "Hello John, call me at 9876543210. "
        "Acme Technologies develops cloud software."
    )

    print("\nSAFE EMAIL TEST")
    passed, messages = check_output(
        safe_email, research, contact_name="John Smith"
    )
    print("RESULT:", "PASSED" if passed else "BLOCKED")
    for message in messages:
        print(message)

    print("\nUNSAFE EMAIL TEST")
    passed, messages = check_output(
        unsafe_email, research, contact_name="John Smith"
    )
    print("RESULT:", "PASSED" if passed else "BLOCKED")
    for message in messages:
        print(message)
