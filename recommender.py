"""
recommender.py
Scores every internship against the student's profile and returns the best matches.

Scoring (out of 100):
    Skills match      -> up to 40 points
    Branch match      -> 20 points
    Location / mode   -> 15 points
    Stipend           -> 15 points
    Duration          -> 10 points

Python concepts used: functions, dictionaries, lists, loops, conditionals,
sorting with a key function, arithmetic.
"""

from safety import is_safe


def skill_score(profile, internship):
    """Up to 40 points, based on how many required skills the student has."""
    required = internship["skills"]
    if len(required) == 0:
        return 0, []
    matched = [skill for skill in required if skill in profile["skills"]]
    score = round(40 * len(matched) / len(required))
    return score, matched


def branch_score(profile, internship):
    """20 points if the internship is open to the student's branch (or to 'Any')."""
    branches = internship["branch"]
    if "any" in branches or profile["branch"] in branches:
        return 20
    return 0


def location_score(profile, internship):
    """15 points if location / work mode suits the student."""
    if internship["mode"].lower() == "remote" and profile["remote_ok"]:
        return 15
    if profile["location"] != "" and profile["location"] == internship["location"].lower():
        return 15
    if profile["location"] == "":          # student has no preference
        return 10
    return 0


def stipend_score(profile, internship):
    """15 points if stipend meets the minimum, partial points if close."""
    minimum = profile["min_stipend"]
    stipend = internship["stipend"]
    if stipend >= minimum:
        return 15
    if minimum > 0 and stipend >= minimum * 0.7:   # within 30% of what they want
        return 7
    return 0


def duration_score(profile, internship):
    """10 points if the internship is not longer than the student can commit."""
    if internship["duration_months"] <= profile["max_duration"]:
        return 10
    return 0


def score_internship(profile, internship):
    """Return a result dictionary with the total score and the reasons."""
    s_skill, matched = skill_score(profile, internship)
    s_branch = branch_score(profile, internship)
    s_location = location_score(profile, internship)
    s_stipend = stipend_score(profile, internship)
    s_duration = duration_score(profile, internship)

    total = s_skill + s_branch + s_location + s_stipend + s_duration

    reasons = []
    if matched:
        reasons.append("Skills matched: " + ", ".join(matched))
    if s_branch > 0:
        reasons.append("Open to your branch")
    if s_location == 15:
        reasons.append("Location / work mode suits you")
    if s_stipend == 15:
        reasons.append("Stipend meets your minimum")
    if s_duration > 0:
        reasons.append("Duration fits your time")

    return {"internship": internship, "score": total, "reasons": reasons}


def recommend(profile, internships, top_n=5, hide_unsafe=True):
    """Score all internships and return the top_n best matches."""
    results = []
    for item in internships:
        if hide_unsafe and not is_safe(item):
            continue                       # skip listings with red flags
        result = score_internship(profile, item)
        # Only recommend internships where at least one of the student's skills matches
        if result["reasons"] and result["reasons"][0].startswith("Skills matched"):
            results.append(result)

    # Highest score first; if two scores tie, higher stipend comes first
    results.sort(key=lambda r: (r["score"], r["internship"]["stipend"]), reverse=True)
    return results[:top_n]
