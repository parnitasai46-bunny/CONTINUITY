from intelligence.continuity_engine import analyze_continuity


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
    },
    {
        "id": "S2",
        "activity_id": "A2",
        "statement": "Assembly finishes on schedule",
        "status": "Unknown"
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
        "status": "Suspected"
    },
    {
        "activity_id": "A3",
        "depends_on_id": "A2",
        "status": "Confirmed"
    }
]

results = analyze_continuity(
    activities,
    assumptions,
    dependencies
)

print("\nINVALID ASSUMPTIONS")
for item in results["invalid_assumptions"]:
    print(item["assumption"])

print("\nAFFECTED ACTIVITIES")
for item in results["affected_activities"]:
    print(item["activity"], "-", item["impact_type"])

print("\nRISK ASSESSMENTS")
for item in results["risk_assessments"]:
    print(
        item["activity"],
        "-",
        item["risk_level"],
        "- Inherited:",
        item["inherited_risks"]
    )

assert len(results["invalid_assumptions"]) == 1
assert len(results["affected_activities"]) == 0
assert len(results["risk_assessments"]) == 3

print("\nCONTINUITY ENGINE TEST PASSED!")