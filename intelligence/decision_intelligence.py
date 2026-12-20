def evaluate_responses(responses):

    evaluated = []

    for response in responses:

        evidence_count = len(response["evidence"])
        recommendation_count = len(response["recommendations"])

        # Transparent heuristic evaluation.
        score = 0

        if response["priority"] == "High":
            score += 3
        elif response["priority"] == "Moderate":
            score += 2
        else:
            score += 1

        score += min(evidence_count, 3)
        score += min(recommendation_count, 2)

        if score >= 7:
            evaluation = "High attention"
        elif score >= 4:
            evaluation = "Moderate attention"
        else:
            evaluation = "Low attention"

        evaluated.append({
            **response,
            "evaluation_score": score,
            "evaluation": evaluation,
            "evidence_count": evidence_count,
            "recommendation_count": recommendation_count,
            "decision_status": "Requires human review"
        })

    return sorted(
        evaluated,
        key=lambda item: item["evaluation_score"],
        reverse=True
    )