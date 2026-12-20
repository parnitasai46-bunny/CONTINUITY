from collections import defaultdict
import re


# Basic operational issue categories.
# These are transparent rules, not a trained ML model.
ISSUE_KEYWORDS = {
    "Equipment": [
        "pump", "motor", "machine", "equipment", "device"
    ],
    "Power": [
        "power", "electricity", "voltage", "outage"
    ],
    "Water": [
        "water", "supply", "leak", "pipe"
    ],
    "Network": [
        "network", "internet", "connection", "server"
    ]
}


def classify_issue(description):
    text = description.lower()

    for category, keywords in ISSUE_KEYWORDS.items():
        if any(keyword in text for keyword in keywords):
            return category

    return "Other"


def analyze_failure_history(records):

    patterns = defaultdict(list)

    for record in records:
        record_id, record_type, description, source, timestamp, status = record

        if record_type.lower() not in ["incident", "maintenance"]:
            continue

        category = classify_issue(description)

        if category != "Other":
            patterns[category].append({
                "record_id": record_id,
                "description": description,
                "source": source,
                "timestamp": timestamp
            })

    recurring_patterns = []

    for category, evidence in patterns.items():

        if len(evidence) >= 2:
            recurring_patterns.append({
                "category": category,
                "occurrences": len(evidence),
                "evidence": evidence,
                "message": (
                    f"Potential recurring {category.lower()} issue "
                    f"identified across {len(evidence)} records."
                )
            })

    return recurring_patterns