from intelligence.capability_discovery import discover_capabilities


def test_capability_discovery():

    records = [
        (
            "INV001",
            "inventory",
            "Replacement component unavailable.",
            "Inventory system",
            "2026-12-19T11:00:00",
            "Unavailable"
        ),

        (
            "INV002",
            "inventory",
            "Spare components available at Facility B.",
            "Inventory system",
            "2026-12-20T09:00:00",
            "Available"
        ),

        (
            "FAC001",
            "facility",
            "Alternative functioning facility.",
            "Facility report",
            "2026-12-20T09:30:00",
            "Active"
        ),

        (
            "INV003",
            "inventory",
            "Replacement component expected tomorrow.",
            "Operations team",
            "2026-12-20T09:45:00",
            "Pending"
        ),

        (
            "INC001",
            "incident",
            "Backup facility required.",
            "Incident report",
            "2026-12-20T10:00:00",
            "Open"
        )
    ]

    results = discover_capabilities(records)

    assert len(results) == 2

    assert results[0]["record_id"] == "INV002"
    assert results[1]["record_id"] == "FAC001"

    for result in results:
        assert result["verification_required"] is True

    print("Capability discovery test passed!")

    for result in results:
        print("\nCapability:", result["capability"])
        print("Source:", result["source"])
        print("Matched keywords:", result["matched_keywords"])
        print("Verification required:", result["verification_required"])


if __name__ == "__main__":
    test_capability_discovery()