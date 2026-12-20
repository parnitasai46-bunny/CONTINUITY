from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

# Small illustrative training dataset.
# These are synthetic examples, not real operational records.

TRAINING_DATA = [
    # EQUIPMENT
    ("Pump stopped functioning unexpectedly", "Equipment"),
    ("Motor bearing failure detected", "Equipment"),
    ("Machine producing unusual noise", "Equipment"),
    ("Mechanical component is damaged", "Equipment"),
    ("Industrial equipment malfunction reported", "Equipment"),
    ("Conveyor belt stopped moving", "Equipment"),
    ("Cooling fan is not rotating", "Equipment"),
    ("Compressor performance has declined", "Equipment"),
    ("Machine requires scheduled servicing", "Equipment"),
    ("Equipment overheating detected", "Equipment"),
    ("Production machine failed during operation", "Equipment"),
    ("Mechanical system is not responding", "Equipment"),
    ("Pump experiencing repeated interruptions", "Equipment"),
    ("Machine vibration exceeds normal levels", "Equipment"),
    ("Equipment inspection identifies a defect", "Equipment"),

    # POWER
    ("Electricity supply interruption reported", "Power"),
    ("Unexpected power outage occurred", "Power"),
    ("Voltage fluctuation detected", "Power"),
    ("Electrical grid failure reported", "Power"),
    ("Transformer malfunction detected", "Power"),
    ("Power distribution system failed", "Power"),
    ("Mains electricity disconnected", "Power"),
    ("Electrical circuit malfunction reported", "Power"),
    ("Generator stopped producing electricity", "Power"),
    ("Power supply restoration is pending", "Power"),
    ("Electrical load exceeded its limit", "Power"),
    ("Facility experienced a blackout", "Power"),
    ("Electricity connection has failed", "Power"),
    ("Electrical infrastructure needs inspection", "Power"),
    ("Power generation interruption detected", "Power"),

    # WATER
    ("Water supply interruption reported", "Water"),
    ("Water leakage detected in building", "Water"),
    ("Storage tank is empty", "Water"),
    ("Water pressure has decreased", "Water"),
    ("Pipeline blockage reported", "Water"),
    ("Water distribution has stopped", "Water"),
    ("Insufficient water available", "Water"),
    ("Water contamination reported", "Water"),
    ("Water reservoir level is low", "Water"),
    ("Pipe has developed a leak", "Water"),
    ("Water pumping supply is interrupted", "Water"),
    ("Water delivery has been delayed", "Water"),
    ("Water flow is inconsistent", "Water"),
    ("Drainage system blockage detected", "Water"),
    ("Water storage capacity is insufficient", "Water"),

    # NETWORK
    ("Internet connection has failed", "Network"),
    ("Server connection unavailable", "Network"),
    ("Network connectivity is unstable", "Network"),
    ("Router is not responding", "Network"),
    ("Communication network interruption detected", "Network"),
    ("Data transmission failure reported", "Network"),
    ("Wireless connectivity has dropped", "Network"),
    ("Network server is unreachable", "Network"),
    ("Internet bandwidth has decreased", "Network"),
    ("Connection between servers failed", "Network"),
    ("Network infrastructure outage reported", "Network"),
    ("Communication link is disconnected", "Network"),
    ("Database server connection lost", "Network"),
    ("Network packet transmission failed", "Network"),
    ("Remote connectivity is unavailable", "Network"),

    # OTHER
    ("Cleaning schedule requires revision", "Other"),
    ("Staff attendance record is missing", "Other"),
    ("Documentation requires updating", "Other"),
    ("Administrative issue reported", "Other"),
    ("Facility inspection is pending", "Other"),
    ("Meeting schedule needs updating", "Other"),
    ("Employee training session postponed", "Other"),
    ("Documentation approval is pending", "Other"),
    ("Administrative records require revision", "Other"),
    ("Staff allocation needs adjustment", "Other"),
    ("Compliance report submission is delayed", "Other"),
    ("Visitor registration record is incomplete", "Other"),
    ("Office supplies need replenishment", "Other"),
    ("Internal communication requires improvement", "Other"),
    ("Facility cleaning activity is incomplete", "Other"),
]

def build_classifier():

    descriptions = [item[0] for item in TRAINING_DATA]
    labels = [item[1] for item in TRAINING_DATA]

    model = Pipeline([
        (
            "tfidf",
            TfidfVectorizer(
                lowercase=True,
                ngram_range=(1, 2)
            )
        ),
        (
            "classifier",
            LogisticRegression(
                max_iter=1000,
                random_state=42
            )
        )
    ])

    model.fit(descriptions, labels)

    return model


# Train the model when this module is imported.
classifier = build_classifier()


def classify_report(description):

    if not description or not description.strip():
        raise ValueError("Report description cannot be empty.")

    prediction = classifier.predict([description])[0]

    return prediction

def evaluate_classifier():

    descriptions = [item[0] for item in TRAINING_DATA]
    labels = [item[1] for item in TRAINING_DATA]

    X_train, X_test, y_train, y_test = train_test_split(
        descriptions,
        labels,
        test_size=0.30,
        random_state=42,
        stratify=labels
    )

    evaluation_model = build_classifier()

    # Evaluate on held-out examples.
    evaluation_model.fit(X_train, y_train)

    predictions = evaluation_model.predict(X_test)

    print("\n========== ML MODEL EVALUATION ==========")

    print("\nAccuracy:")
    print(accuracy_score(y_test, predictions))

    print("\nClassification Report:")
    print(classification_report(y_test, predictions, zero_division=0))

    print("\nConfusion Matrix:")
    print(confusion_matrix(y_test, predictions))

    print("\n=========================================")