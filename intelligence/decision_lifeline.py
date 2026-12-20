def evaluate_decisions(records):

    interventions = []

    inventory_records = [
        record for record in records
        if record[1].lower() == "inventory"
    ]

    plan_records = [
        record for record in records
        if record[1].lower() == "plan"
    ]

    for plan in plan_records:

        plan_description = plan[2].lower()

        for inventory in inventory_records:

            inventory_description = inventory[2].lower()

            unavailable = any(
                word in inventory_description
                for word in [
                    "unavailable",
                    "missing",
                    "out of stock",
                    "delayed"
                ]
            )

            if not unavailable:
                continue

            # Check whether the plan depends on the unavailable resource.
            relevant_words = [
                word for word in inventory_description.split()
                if len(word) > 4
            ]

            matching_words = [
                word for word in relevant_words
                if word in plan_description
            ]

            if matching_words:

                interventions.append({
                    "title": "Reassess operational plan",
                    "reason": (
                        f"The plan may depend on an unavailable resource. "
                        f"Constraint: {inventory[2]}"
                    ),
                    "priority": "High",
                    "owner": "Operations team",
                    "dependency": inventory[2],
                    "status": "Pending"
                })

    return interventions