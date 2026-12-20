def analyze_assumptions(assumptions, activities):

    activity_lookup = {
        activity["id"]: activity
        for activity in activities
    }

    invalid_assumptions = []

    for assumption in assumptions:

        if assumption["status"] != "Invalid":
            continue

        activity_id = assumption["activity_id"]

        activity = activity_lookup.get(activity_id)

        if activity is None:
            continue

        invalid_assumptions.append({
            "assumption_id": assumption["id"],
            "activity_id": activity_id,
            "activity": activity["title"],
            "assumption": assumption["statement"],
            "status": "Invalid",
            "impact": "Original planning conditions may no longer hold.",
            "requires_review": True
        })

    return invalid_assumptions