import re


STOP_WORDS = {
    "the", "is", "a", "an", "and", "or", "of",
    "to", "in", "on", "for", "with", "from",
    "available", "unavailable", "need"
}


TRANSFORMATION_PATTERNS = [
    {
        "need": ["equipment", "component", "pump"],
        "capability": ["alternate", "alternative", "facility", "backup", "shared"],
        "suggestion": (
            "Explore temporarily shifting operations "
            "to an alternative functioning facility."
        )
    },
    {
        "need": ["equipment", "component", "pump"],
        "capability": ["inventory", "spare", "stock", "resource"],
        "suggestion": (
            "Check whether another verified location "
            "can temporarily provide the required resource."
        )
    },
    {
        "need": ["power", "electricity"],
        "capability": ["backup", "alternative", "facility"],
        "suggestion": (
            "Evaluate whether operations can temporarily "
            "use an alternative approved facility."
        )
    },
    {
        "need": ["network", "internet", "connection"],
        "capability": ["offline", "local", "manual"],
        "suggestion": (
            "Explore whether essential activities can "
            "temporarily continue through an offline process."
        )
    },
    {
        "need": ["water", "supply"],
        "capability": ["alternate", "alternative", "backup", "storage"],
        "suggestion": (
            "Evaluate whether an approved alternative "
            "supply or existing reserve can meet the need."
        )
    }
]


def extract_keywords(text):

    words = re.findall(r"[a-zA-Z]+", text.lower())

    return {
        word for word in words
        if word not in STOP_WORDS and len(word) > 2
    }


def find_transformations(unmet_need, available_capabilities):

    need_keywords = extract_keywords(unmet_need)

    suggestions = []

    for capability in available_capabilities:

        capability_keywords = extract_keywords(capability)

        best_match = None
        best_score = 0

        for pattern in TRANSFORMATION_PATTERNS:

            need_match = need_keywords.intersection(
                pattern["need"]
            )

            capability_match = capability_keywords.intersection(
                pattern["capability"]
            )

            if need_match and capability_match:

                score = len(capability_match)

                if score > best_score:

                    best_score = score

                    best_match = {
                        "capability": capability,
                        "suggestion": pattern["suggestion"],
                        "matched_need": sorted(need_match),
                        "matched_capability": sorted(capability_match),
                        "verification_required": True
                    }

        if best_match:
            suggestions.append(best_match)

    return suggestions