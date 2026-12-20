from intelligence.assumption_intelligence import analyze_assumptions
from intelligence.dependency_intelligence import analyze_change


def analyze_operational_change(
    assumptions,
    activities,
    dependencies
):

    invalid_assumptions = analyze_assumptions(
        assumptions,
        activities
    )

    combined_impacts = []

    for assumption in invalid_assumptions:

        impacts = analyze_change(
            changed_entity_id=assumption["activity_id"],
            change_description=(
                f"Invalid assumption: {assumption['assumption']}"
            ),
            activities=activities,
            dependencies=dependencies
        )

        combined_impacts.append({
            "invalidated_assumption": assumption,
            "affected_activities": impacts
        })

    return combined_impacts