from intelligence.assumption_intelligence import analyze_assumptions
from intelligence.dependency_intelligence import analyze_change
from intelligence.risk_intelligence import analyze_risks, propagate_risks


def analyze_continuity(activities, assumptions, dependencies):

    invalid_assumptions = analyze_assumptions(
        assumptions,
        activities
    )

    direct_impacts = []

    for assumption in invalid_assumptions:

        impacts = analyze_change(
            changed_entity_id=assumption["activity_id"],
            change_description=assumption["assumption"],
            activities=activities,
            dependencies=dependencies
        )

        direct_impacts.extend(impacts)

    risks = analyze_risks(
        activities,
        assumptions,
        dependencies
    )

    propagated_risks = propagate_risks(
        risks,
        dependencies
    )

    return {
        "invalid_assumptions": invalid_assumptions,
        "affected_activities": direct_impacts,
        "risk_assessments": propagated_risks
    }