from intelligence.continuity_engine import analyze_continuity
from intelligence.response_generation import generate_responses
from intelligence.decision_intelligence import evaluate_responses
from intelligence.outcome_memory import attach_historical_outcomes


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
responses = attach_historical_outcomes(responses)

decisions = evaluate_responses(responses)


for decision in decisions:

    print("\nActivity:", decision["activity"])
    print("Evaluation score:", decision["evaluation_score"])
    print("Attention:", decision["evaluation"])
    print("Evidence:", decision["evidence"])
    print("Decision status:", decision["decision_status"])

    print("Historical outcomes:")

    for outcome in decision["historical_outcomes"]:
        print("  Previous intervention:", outcome["title"])
        print("  Previous outcome:", outcome["outcome"])
        print("  Similarity:", outcome["similarity"])


assert len(decisions) == len(responses)

assert all(
    decision["decision_status"] == "Requires human review"
    for decision in decisions
)

assert decisions[0]["evaluation_score"] >= decisions[-1]["evaluation_score"]

print("\nDecision Intelligence test passed!")


assert all(
    "historical_outcomes" in decision
    for decision in decisions
)