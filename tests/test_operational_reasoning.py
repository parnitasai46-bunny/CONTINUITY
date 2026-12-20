from intelligence.operational_reasoning import (
    analyze_operational_change
)


activities = [
    {"id": "A1", "title": "Assemble product"},
    {"id": "A2", "title": "Inspect product"},
    {"id": "A3", "title": "Prepare final delivery"}
]


assumptions = [
    {
        "id": "S1",
        "activity_id": "A1",
        "statement": "Replacement component arrives tomorrow",
        "status": "Invalid"
    }
]


dependencies = [
    {
        "activity_id": "A1",
        "depends_on_id": "R1",
        "status": "Confirmed"
    },
    {
        "activity_id": "A2",
        "depends_on_id": "A1",
        "status": "Confirmed"
    },
    {
        "activity_id": "A3",
        "depends_on_id": "A2",
        "status": "Confirmed"
    }
]


results = analyze_operational_change(
    assumptions,
    activities,
    dependencies
)


for result in results:

    print("\nInvalidated assumption:")
    print(result["invalidated_assumption"]["assumption"])

    print("\nPotentially affected activities:")

    for impact in result["affected_activities"]:
        print(
            impact["activity"],
            "—",
            impact["impact_type"]
        )


assert len(results) == 1

assert len(results[0]["affected_activities"]) == 2

print("\nOperational Reasoning integration test passed!")