from intelligence.outcome_memory import find_related_outcomes


def test_outcome_memory():

    report = (
        "Equipment interruptions continue "
        "because replacement components are unavailable."
    )

    results = find_related_outcomes(report)

    print("\nHistorical evidence search:")

    for result in results:

        print("\nIntervention:", result["title"])
        print("Outcome:", result["outcome"])
        print("Similarity:", result["similarity"])
        print("Matched keywords:", result["matched_keywords"])

    print("\nOutcome memory test passed!")


if __name__ == "__main__":
    test_outcome_memory()