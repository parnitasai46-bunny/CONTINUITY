from intelligence.risk_intelligence import analyze_risks
from intelligence.risk_intelligence import (
    analyze_risks,
    propagate_risks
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


results = analyze_risks(
    activities,
    assumptions,
    dependencies
)


for result in results:
    print(result)


assert results[0]["risk_score"] == 3
assert results[0]["risk_level"] == "High"

assert results[1]["risk_score"] == 2
assert results[1]["risk_level"] == "Moderate"

assert results[2]["risk_score"] == 0
assert results[2]["risk_level"] == "Low"

print("\nRisk Intelligence test passed!")

propagated = propagate_risks(
    results,
    dependencies
)

for result in propagated:
    print(
        result["activity"],
        "Inherited risks:",
        result["inherited_risks"]
    )

assert propagated[1]["has_inherited_risk"] is False
assert propagated[2]["has_inherited_risk"] is True

print("\nDirect risk propagation test passed!")

# Test recursive propagation after verifying the dependency.

confirmed_dependencies = [
    {
        **dependency,
        "status": "Confirmed"
    }
    for dependency in dependencies
]

recursive_results = propagate_risks(
    results,
    confirmed_dependencies
)

delivery = next(
    result for result in recursive_results
    if result["activity_id"] == "A3"
)

inherited_sources = {
    item["source_activity"]
    for item in delivery["inherited_risks"]
}

assert inherited_sources == {"A1", "A2"}

print("\nRecursive risk propagation test passed!")
print("Delivery inherits risk from:", inherited_sources)