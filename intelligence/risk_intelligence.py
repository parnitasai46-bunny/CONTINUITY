def analyze_risks(activities, assumptions, dependencies):

    risk_results = []

    for activity in activities:

        activity_id = activity["id"]
        risk_factors = []
        risk_score = 0

        # Examine assumptions associated with this activity.
        for assumption in assumptions:

            if assumption["activity_id"] != activity_id:
                continue

            if assumption["status"] == "Invalid":
                risk_score += 3
                risk_factors.append(
                    f"Invalid assumption: {assumption['statement']}"
                )

            elif assumption["status"] == "Unknown":
                risk_score += 1
                risk_factors.append(
                    f"Unverified assumption: {assumption['statement']}"
                )

        # Examine uncertain dependencies.
        for dependency in dependencies:

            if dependency["activity_id"] != activity_id:
                continue

            if dependency["status"] == "Suspected":
                risk_score += 1
                risk_factors.append(
                    f"Unverified dependency: {dependency['depends_on_id']}"
                )

        # Assign a transparent heuristic risk level.
        if risk_score >= 3:
            risk_level = "High"
        elif risk_score >= 1:
            risk_level = "Moderate"
        else:
            risk_level = "Low"

        risk_results.append({
            "activity_id": activity_id,
            "activity": activity["title"],
            "risk_score": risk_score,
            "risk_level": risk_level,
            "risk_factors": risk_factors,
            "requires_review": risk_score > 0
        })

    return risk_results

def propagate_risks(risk_results, dependencies):

    risk_lookup = {
        result["activity_id"]: result
        for result in risk_results
    }

    propagated_results = []

    for result in risk_results:

        inherited_risks = []
        visited = {result["activity_id"]}

        def trace(current_id, chain):

            for dependency in dependencies:

                if (
                    dependency["activity_id"] != current_id
                    or dependency["status"] != "Confirmed"
                ):
                    continue

                source_id = dependency["depends_on_id"]

                if source_id in visited:
                    continue

                visited.add(source_id)

                source_risk = risk_lookup.get(source_id)

                if source_risk and source_risk["risk_score"] > 0:

                    inherited_risks.append({
                        "source_activity": source_id,
                        "source_risk": source_risk["risk_level"],
                        "dependency_chain": chain + [source_id]
                    })

                trace(
                    source_id,
                    chain + [source_id]
                )

        trace(result["activity_id"], [result["activity_id"]])

        propagated_results.append({
            **result,
            "inherited_risks": inherited_risks,
            "has_inherited_risk": bool(inherited_risks)
        })

    return propagated_results