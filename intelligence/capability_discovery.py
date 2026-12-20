import re


AVAILABILITY_KEYWORDS = {
    "available",
    "operational",
    "functioning",
    "functional",
    "spare",
    "backup",
    "shared",
    "alternative",
    "reserve"
}

UNAVAILABILITY_KEYWORDS = {
    "unavailable",
    "missing",
    "delayed",
    "unusable",
    "broken",
    "failed",
    "blocked"
}

NEGATIVE_PHRASES = [
    "out of stock",
    "not available",
    "no stock",
    "not operational",
    "not functioning",
    "not functional",
    "expected tomorrow"
]


def discover_capabilities(records):

    discovered = []

    for record in records:

        record_id, record_type, description, source, timestamp, status = record

        record_type = record_type.lower()
        description_lower = description.lower()
        status_lower = (status or "").lower()

        # Only inspect relevant operational records.
        if record_type not in {
            "inventory",
            "resource",
            "facility",
            "capability"
        }:
            continue

        # Reject explicitly unavailable resources.
        if any(
            phrase in description_lower
            for phrase in NEGATIVE_PHRASES
        ):
            continue

        words = set(
            re.findall(r"[a-zA-Z]+", description_lower)
        )

        if words.intersection(UNAVAILABILITY_KEYWORDS):
            continue

        if status_lower in {
            "unavailable",
            "missing",
            "blocked",
            "failed"
        }:
            continue

        # Identify potential availability evidence.
        matched_keywords = words.intersection(
            AVAILABILITY_KEYWORDS
        )

        if not matched_keywords:
            continue

        discovered.append({
            "capability": description,
            "record_id": record_id,
            "source": source,
            "timestamp": timestamp,
            "record_status": status,
            "matched_keywords": sorted(matched_keywords),
            "verification_required": True
        })

    return discovered