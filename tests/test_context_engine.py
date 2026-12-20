from intelligence.context_engine import reconstruct_context
from datetime import datetime


def test_context_reconstruction():

    records = [
        (
            "INC001",
            "incident",
            "Pump interruptions reported repeatedly.",
            "Facility report",
            "2026-12-19T09:00:00",
            "Open"
        ),
        (
            "MNT001",
            "maintenance",
            "Similar interruption recorded previously.",
            "Maintenance log",
            "2026-12-18T10:00:00",
            "Completed"
        ),
        (
            "INV001",
            "inventory",
            "Replacement component unavailable.",
            "Inventory system",
            "2026-12-19T11:00:00",
            "Unavailable"
        ),
        (
            "PLN001",
            "plan",
            "Equipment expected to resume tomorrow.",
            "Operations team",
            "2026-12-19T12:00:00",
            "Active"
        )
    ]

    insights = reconstruct_context(records)

    assert len(insights) >= 4

    categories = [item["category"] for item in insights]

    assert "INCIDENTS" in categories
    assert "MAINTENANCE HISTORY" in categories
    assert "RESOURCE CONSTRAINT" in categories
    assert "ACTIVE PLANS" in categories

    print("Context reconstruction test passed!")

def test_temporal_relevance():

    records = [
        (
            "PLN001",
            "plan",
            "Replacement component expected tomorrow.",
            "Operations team",
            "2026-12-19T12:00:00",
            "Active"
        )
    ]

    current_time = datetime(2026, 12, 20, 16, 2)

    insights = reconstruct_context(
        records,
        current_time=current_time
    )

    temporal_insights = [
        item for item in insights
        if item["category"] == "TEMPORAL VERIFICATION"
    ]

    assert len(temporal_insights) == 1
    assert temporal_insights[0]["status"] == "Due for verification"

    print("Temporal relevance test passed!")

if __name__ == "__main__":
    test_context_reconstruction()