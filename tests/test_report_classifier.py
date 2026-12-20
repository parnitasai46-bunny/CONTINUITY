from intelligence.report_classifier import classify_report


def test_report_classifier():

    test_cases = [
        ("Pump stopped functioning unexpectedly", "Equipment"),
        ("Electricity supply interruption reported", "Power"),
        ("Water supply is unavailable", "Water"),
        ("Internet connection has failed", "Network"),
        ("Administrative documentation needs updating", "Other")
    ]

    for description, expected in test_cases:

        prediction = classify_report(description)

        print(
            f"Report: {description}\n"
            f"Predicted: {prediction}\n"
            f"Expected: {expected}\n"
        )

        assert prediction == expected

    print("ML classification tests passed!")


if __name__ == "__main__":
    test_report_classifier()