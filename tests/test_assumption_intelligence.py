from intelligence.assumption_intelligence import analyze_assumptions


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
    },
    {
        "id": "S3",
        "activity_id": "A3",
        "statement": "Inspection finishes on schedule",
        "status": "Valid"
    }
]


results = analyze_assumptions(
    assumptions,
    activities
)


for result in results:
    print(result)


assert len(results) == 1

assert results[0]["assumption_id"] == "S1"

assert results[0]["activity"] == "Assemble product"

assert results[0]["requires_review"] is True

print("\nAssumption Intelligence test passed!")