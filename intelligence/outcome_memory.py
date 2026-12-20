import re
from core.database import get_connection


STOP_WORDS = {
    "the", "is", "a", "an", "and", "or", "of",
    "to", "in", "on", "for", "with", "was",
    "were", "has", "have", "had", "this",
    "that", "after", "before", "from"
}


def extract_keywords(text):

    words = re.findall(r"[a-zA-Z]+", text.lower())

    return {
        word for word in words
        if word not in STOP_WORDS and len(word) > 2
    }


def find_related_outcomes(current_report, limit=5):

    current_keywords = extract_keywords(current_report)

    if not current_keywords:
        return []

    with get_connection() as conn:

        rows = conn.execute("""
            SELECT
                i.intervention_id,
                i.title,
                i.reason,
                i.priority,
                o.outcome,
                o.description,
                o.observed_at
            FROM interventions i
            JOIN intervention_outcomes o
            ON i.intervention_id = o.intervention_id
        """).fetchall()

    matches = []

    for row in rows:

        historical_text = (
            str(row[1]) + " " +
            str(row[2]) + " " +
            str(row[5])
        )

        historical_keywords = extract_keywords(historical_text)

        if not historical_keywords:
            continue

        common = current_keywords.intersection(
            historical_keywords
        )

        similarity = len(common) / len(
            current_keywords.union(historical_keywords)
        )

        if similarity > 0:

            matches.append({
                "intervention_id": row[0],
                "title": row[1],
                "reason": row[2],
                "priority": row[3],
                "outcome": row[4],
                "description": row[5],
                "observed_at": row[6],
                "similarity": round(similarity, 3),
                "matched_keywords": sorted(common)
            })

    matches.sort(
        key=lambda x: x["similarity"],
        reverse=True
    )

    return matches[:limit]

def attach_historical_outcomes(responses):

    enriched_responses = []

    for response in responses:

        current_report = " ".join([
            response["activity"],
            " ".join(response["recommendations"]),
            " ".join(response["evidence"])
        ])

        historical_outcomes = find_related_outcomes(
            current_report
        )

        enriched_response = {
            **response,
            "historical_outcomes": historical_outcomes
        }

        enriched_responses.append(enriched_response)

    return enriched_responses

def get_all_recorded_outcomes():

    with get_connection() as conn:

        rows = conn.execute("""
            SELECT
                i.intervention_id,
                i.title,
                i.reason,
                o.outcome,
                o.description,
                o.observed_at
            FROM interventions i
            JOIN intervention_outcomes o
            ON i.intervention_id = o.intervention_id
            ORDER BY o.observed_at DESC
        """).fetchall()

    return [
        {
            "intervention_id": row[0],
            "title": row[1],
            "reason": row[2],
            "outcome": row[3],
            "description": row[4],
            "observed_at": row[5]
        }
        for row in rows
    ]