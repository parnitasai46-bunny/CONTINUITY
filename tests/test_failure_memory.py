from intelligence.failure_memory import analyze_failure_history


def test_failure_memory():

    records = [
        (
            "INC001", "incident",
            "Pump stopped unexpectedly.",
            "Facility report",
            "2026-12-19T09:00:00", "Open"
        ),
        (
            "MNT001", "maintenance",
            "Previous pump interruption recorded.",
            "Maintenance log",
            "2026-12-18T10:00:00", "Completed"
        ),
        (
            "INC002", "incident",
            "Water supply interruption reported.",
            "Facility report",
            "2026-12-19T12:00:00", "Open"
        )
    ]

    patterns = analyze_failure_history(records)

    assert len(patterns) >= 1

    equipment_pattern = next(
        item for item in patterns
        if item["category"] == "Equipment"
    )

    assert equipment_pattern["occurrences"] == 2

    print("Failure memory test passed!")


if __name__ == "__main__":
    test_failure_memory()