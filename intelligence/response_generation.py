def generate_responses(analysis):

    consolidated = {}

    def add_response(
        activity_id,
        activity,
        recommendation,
        reason,
        priority
    ):

        if activity_id not in consolidated:

            consolidated[activity_id] = {
                "activity_id": activity_id,
                "activity": activity,
                "recommendations": [],
                "evidence": [],
                "priority": "Low",
                "verification_required": True,
                "approval_required": True,
                "status": "Proposed"
            }

        result = consolidated[activity_id]

        if recommendation not in result["recommendations"]:
            result["recommendations"].append(recommendation)

        if reason not in result["evidence"]:
            result["evidence"].append(reason)

        priority_order = {
            "Low": 1,
            "Moderate": 2,
            "High": 3
        }

        if priority_order[priority] > priority_order[result["priority"]]:
            result["priority"] = priority

    # Invalid assumptions
    for assumption in analysis["invalid_assumptions"]:

        add_response(
            assumption["activity_id"],
            assumption["activity"],
            "Verify the changed condition and reassess the original plan.",
            assumption["assumption"],
            "High"
        )

    # Dependency impacts
    for impact in analysis["affected_activities"]:

        add_response(
            impact["activity_id"],
            impact["activity"],
            "Review scheduling and prerequisites.",
            "Dependency impact detected",
            "High" if impact["impact_type"] == "Direct" else "Moderate"
        )

    # Risk assessments
    for risk in analysis["risk_assessments"]:

        if risk["risk_level"] == "Low":
            continue

        add_response(
            risk["activity_id"],
            risk["activity"],
            "Review risk factors and planning assumptions.",
            "; ".join(risk["risk_factors"]),
            risk["risk_level"]
        )

    return list(consolidated.values())