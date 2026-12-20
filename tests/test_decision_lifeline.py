from intelligence.decision_lifeline import evaluate_decisions


def test_decision_lifeline():

    records = [
        (
            "INV001", "inventory",
            "Replacement component unavailable.",
            "Inventory system",
            "2026-12-19T11:00:00",
            "Unavailable"
        ),
        (
            "PLN001", "plan",
            "Replacement component expected tomorrow.",
            "Operations team",
            "2026-12-19T12:00:00",
            "Active"
        )
    ]

    interventions = evaluate_decisions(records)

    assert len(interventions) >= 1

    assert interventions[0]["priority"] == "High"

    assert interventions[0]["status"] == "Pending"

    print("Decision lifeline test passed!")


if __name__ == "__main__":
    test_decision_lifeline()