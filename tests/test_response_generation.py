from intelligence.continuity_engine import analyze_continuity
from intelligence.response_generation import generate_responses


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
        "status": "Confirmed"
    },
    {
        "activity_id": "A3",
        "depends_on_id": "A2",
        "status": "Confirmed"
    }
]


analysis = analyze_continuity(
    activities,
    assumptions,
    dependencies
)

responses = generate_responses(analysis)


for response in responses:
    print("\nActivity:", response["activity"])
    print("Priority:", response["priority"])
    print("Recommendations:", response["recommendations"])
    print("Evidence:", response["evidence"])


assert len(responses) > 0

assert all(
    response["verification_required"] is True
    for response in responses
)

assert all(
    response["approval_required"] is True
    for response in responses
)

assert all(
    response["status"] == "Proposed"
    for response in responses
)

print("\nResponse Generation test passed!")