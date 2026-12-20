from intelligence.dependency_intelligence import analyze_change


activities = [
    {"id": "A1", "title": "Assemble product"},
    {"id": "A2", "title": "Inspect product"},
    {"id": "A3", "title": "Prepare final delivery"}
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

results = analyze_change(
    changed_entity_id="R1",
    change_description="Replacement component unavailable",
    activities=activities,
    dependencies=dependencies
)

for result in results:
    print(result)

assert len(results) == 3

assert results[0]["activity"] == "Assemble product"
assert results[1]["activity"] == "Inspect product"
assert results[2]["activity"] == "Prepare final delivery"

print("\nDependency Intelligence test passed!")

# Test 2: Suspected dependencies must not trigger impact propagation.

suspected_dependencies = [
    {
        "activity_id": "A1",
        "depends_on_id": "R1",
        "status": "Suspected"
    }
]

suspected_results = analyze_change(
    changed_entity_id="R1",
    change_description="Replacement component unavailable",
    activities=activities,
    dependencies=suspected_dependencies
)

assert suspected_results == []

print("Suspected dependency test passed!")