"""
safety.py
A basic safety check that flags internships showing common scam signs.

Python concepts used: functions, lists, string methods, conditionals.
"""

# Words that often appear in fake internship offers
WARNING_WORDS = ["registration fee", "refundable", "security deposit", "pay rs",
                 "guaranteed earnings", "without any work", "pay and get"]

HIGH_STIPEND_LIMIT = 20000      # Very high stipend for a 1-month, no-skill role is suspicious


def check_safety(internship):
    """
    Return a list of warning messages for one internship.
    An empty list means no red flags were found.
    """
    warnings = []
    text = internship["description"].lower()

    # Rule 1: a genuine internship never asks the student to pay
    if internship["fee"] > 0:
        warnings.append("Asks you to pay a fee of Rs " + str(internship["fee"]))

    # Rule 2: look for typical scam phrases in the description
    for word in WARNING_WORDS:
        if word in text:
            warnings.append("Suspicious phrase in description: '" + word + "'")

    # Rule 3: stipend that is too good to be true for a short, low-skill role
    if internship["stipend"] >= HIGH_STIPEND_LIMIT and internship["duration_months"] <= 1:
        warnings.append("Unusually high stipend for a 1-month role")

    # Rule 4: no real skills required
    if len(internship["skills"]) == 0 or internship["skills"] == ["none"]:
        warnings.append("No skills required at all")

    return warnings


def is_safe(internship):
    """True if the internship has no red flags."""
    return len(check_safety(internship)) == 0


def safety_label(internship):
    """Short label shown next to each listing."""
    count = len(check_safety(internship))
    if count == 0:
        return "SAFE"
    elif count == 1:
        return "CAUTION"
    else:
        return "HIGH RISK"
