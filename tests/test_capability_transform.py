from intelligence.capability_transform import find_transformations


def test_capability_transform():

    unmet_need = "Replacement equipment component unavailable"

    available_capabilities = [
        "Alternative functioning facility",
        "Shared spare resource inventory",
        "Administrative documentation"
    ]

    results = find_transformations(
        unmet_need,
        available_capabilities
    )

    assert len(results) == 2

    for result in results:

        assert result["suggestion"]
        assert result["verification_required"] is True

    print("Capability transformation test passed!")

    for result in results:

        print("\nAvailable capability:", result["capability"])
        print("Proposed transformation:", result["suggestion"])
        print("Verification required:", result["verification_required"])


if __name__ == "__main__":
    test_capability_transform()