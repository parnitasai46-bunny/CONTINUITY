def analyze_change(
    changed_entity_id,
    change_description,
    activities,
    dependencies
):
    """
    Identify activities affected by a change
    and trace downstream consequences.

    Only confirmed dependencies are used.
    """

    confirmed_dependencies = [
        dependency for dependency in dependencies
        if dependency["status"] == "Confirmed"
    ]

    affected = []
    visited = set()

    def trace(entity_id, impact_type, chain):

        for dependency in confirmed_dependencies:

            if dependency["depends_on_id"] != entity_id:
                continue

            activity_id = dependency["activity_id"]

            if activity_id in visited:
                continue

            visited.add(activity_id)

            activity = next(
                (
                    item for item in activities
                    if item["id"] == activity_id
                ),
                None
            )

            if activity is None:
                continue

            current_chain = chain + [activity["title"]]

            affected.append({
                "activity_id": activity_id,
                "activity": activity["title"],
                "impact_type": impact_type,
                "change": change_description,
                "dependency_chain": current_chain
            })

            # Trace activities that depend on this activity.
            trace(
                activity_id,
                "Downstream",
                current_chain
            )

    trace(
        changed_entity_id,
        "Direct",
        [change_description]
    )

    return affected