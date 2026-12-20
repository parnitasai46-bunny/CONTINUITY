from collections import defaultdict
from datetime import datetime, timedelta

def reconstruct_context(records, current_time=None):

    if current_time is None:
        current_time = datetime.now()
    """
    Reconstruct the current operational situation
    from fragmented records.
    """

    grouped_records = defaultdict(list)

    for record in records:
        record_id, record_type, description, source, timestamp, status = record

        grouped_records[record_type.lower()].append({
            "id": record_id,
            "description": description,
            "source": source,
            "timestamp": timestamp,
            "status": status
        })

    insights = []

    # Identify reported incidents
    incidents = grouped_records.get("incident", [])

    if incidents:
        insights.append({
            "category": "INCIDENTS",
            "message": f"{len(incidents)} incident record(s) identified.",
            "evidence": [item["description"] for item in incidents],
            "confidence": "Confirmed records"
        })

    # Identify maintenance history
    maintenance = grouped_records.get("maintenance", [])

    if maintenance:
        insights.append({
            "category": "MAINTENANCE HISTORY",
            "message": f"{len(maintenance)} maintenance record(s) found.",
            "evidence": [item["description"] for item in maintenance],
            "confidence": "Recorded history"
        })

    # Identify resource constraints
    inventory = grouped_records.get("inventory", [])

    for item in inventory:
        description = item["description"].lower()

        if any(word in description for word in [
            "unavailable", "missing", "out of stock", "delayed"
        ]):
            insights.append({
                "category": "RESOURCE CONSTRAINT",
                "message": item["description"],
                "evidence": [item["source"]],
                "confidence": "Reported constraint"
            })

    # Identify existing operational plans
    plans = grouped_records.get("plan", [])

    if plans:
        insights.append({
            "category": "ACTIVE PLANS",
            "message": f"{len(plans)} operational plan(s) identified.",
            "evidence": [item["description"] for item in plans],
            "confidence": "Recorded plans"
        })

        # Identify plans requiring temporal verification

    for item in plans:

        description = item["description"].lower()

        if "tomorrow" in description:

            try:
                recorded_at = datetime.fromisoformat(
                    item["timestamp"]
                )

                expected_date = recorded_at.date() + timedelta(days=1)

                if expected_date <= current_time.date():

                    insights.append({
                        "category": "TEMPORAL VERIFICATION",
                        "message": (
                            f"Plan requires verification: "
                            f"{item['description']}"
                        ),
                        "evidence": [
                            item["id"],
                            item["timestamp"],
                            f"Expected date: {expected_date}"
                        ],
                        "confidence": "Recorded estimate; arrival unverified",
                        "status": "Due for verification"
                    })

            except (ValueError, TypeError):
                pass


    return insights