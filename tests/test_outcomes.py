from core.database import (
    initialize_database,
    save_intervention,
    save_intervention_outcome,
    get_intervention_outcomes
)

import uuid


def test_outcome_tracking():

    initialize_database()

    intervention_id = str(uuid.uuid4())

    intervention = {
        "title": "Test intervention",
        "reason": "Testing outcome tracking",
        "priority": "Medium",
        "owner": "Test team",
        "dependency": "None",
        "status": "Completed"
    }

    save_intervention(intervention_id, intervention)

    save_intervention_outcome(
        str(uuid.uuid4()),
        intervention_id,
        "Improved",
        "The test situation improved after the intervention."
    )

    outcomes = get_intervention_outcomes(intervention_id)

    assert len(outcomes) == 1
    assert outcomes[0][2] == "Improved"

    print("Outcome tracking test passed!")


if __name__ == "__main__":
    test_outcome_tracking()