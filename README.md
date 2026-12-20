# CONTINUITY
### The Adaptive Operational Intelligence Engine

CONTINUITY is an adaptive operational intelligence system designed to help organizations understand operational disruptions, identify dependencies, evaluate risks, discover alternative capabilities, and make better-informed decisions.

Rather than simply recording operational problems, CONTINUITY connects historical records, recurring failures, changing conditions, dependencies, and intervention outcomes to support continuity-oriented decision-making.

## Problem Statement

Operational disruptions rarely occur in isolation.

A resource shortage, equipment interruption, or infrastructure failure can affect multiple dependent activities. Traditional monitoring systems may record individual incidents without connecting them to their wider operational consequences.

CONTINUITY addresses this challenge by bringing operational context, historical evidence, dependency intelligence, and adaptive reasoning together in one system.

## Key Features

### 1. Context Reconstruction
Reconstructs operational context from historical records and identifies relevant incidents, maintenance activities, resource constraints, and plans.

### 2. Temporal Verification
Identifies operational estimates that have reached their expected dates and require verification, without automatically assuming that planned events occurred or failed.

### 3. Failure Memory
Identifies recurring operational failure patterns using recorded history.

### 4. Decision Lifeline
Connects operational changes with potentially affected activities and decision requirements.

### 5. Intelligent Report Classification
Uses machine learning to classify operational reports into categories such as Equipment, Power, Water, Network, and Other.

### 6. Intervention Management
Supports the creation and management of proposed operational interventions.

### 7. Outcome Tracking and Learning
Records intervention outcomes and retrieves historical evidence to support future decision-making.

### 8. Capability Discovery
Identifies potentially available capabilities from operational records.

### 9. Capability Transformation
Explores alternative ways of addressing unmet operational needs using discovered capabilities.

### 10. Dependency and Risk Intelligence
Examines dependency chains, invalid assumptions, downstream impacts, and risk propagation across activities.

### 11. AI-Powered Investigation
Uses AWS Strands Agents with Google Gemini as the model provider to investigate operational situations.

The investigation agent retrieves existing operational evidence, examines recurring failures, checks temporal insights, and searches historical outcomes.

It provides evidence-based analysis and verification recommendations. It does not autonomously execute operational interventions or modify operational records.

## Technology Stack

- Python
- Streamlit
- SQLite
- Pandas
- Scikit-learn
- AWS Strands Agents
- Google Gemini API

## Architecture

```text
                 CONTINUITY
                     |
          Streamlit Application
                     |
          Operational Intelligence
                     |
     +---------------+----------------+
     |               |                |
 Context Engine  Failure Memory   Decision Engine
     |               |                |
     +---------------+----------------+
                     |
             Adaptive Intelligence
                     |
     +---------------+----------------+
     |               |                |
 Dependency      Risk            Capability
 Intelligence  Intelligence     Discovery
     |               |                |
     +---------------+----------------+
                     |
              Outcome Memory
                     |
             Historical Evidence
                     |
             AI Investigation
                     |
          AWS Strands Agents
                     |
              Google Gemini
                     |
          Evidence-Based Analysis
```

## Project Structure

```text
CONTINUITY/
│
├── agents/
│   └── continuity_agent.py
│
├── core/
│   ├── database.py
│   └── models.py
│
├── data/
│   └── continuity.db
│
├── intelligence/
│   ├── assumption_intelligence.py
│   ├── capability_discovery.py
│   ├── capability_transform.py
│   ├── context_engine.py
│   ├── continuity_engine.py
│   ├── decision_intelligence.py
│   ├── decision_lifeline.py
│   ├── dependency_intelligence.py
│   ├── failure_memory.py
│   ├── microcapability_network.py
│   ├── operational_reasoning.py
│   ├── outcome_memory.py
│   ├── report_classifier.py
│   ├── response_generation.py
│   └── risk_intelligence.py
│
├── tests/
│
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Setup

### Prerequisites

- Python
- Git
- Google Gemini API key for AI investigation

### 1. Clone the repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd CONTINUITY
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure the Gemini API key

In PowerShell:

```powershell
$env:GEMINI_API_KEY="YOUR_API_KEY"
```

Keep your API key private. Never commit it to GitHub.

### 5. Launch the application

```bash
streamlit run app.py
```

The application initializes its SQLite database automatically.

## Testing

CONTINUITY includes test modules covering its database, operational intelligence, machine learning, adaptive capabilities, risk analysis, and decision-making components.

All 18 existing test modules passed during the development regression run.

The report classification model achieved approximately **69.57% accuracy** on a test set of 23 samples during the recorded evaluation.

This is an initial evaluation result, not a claim of production-level classification accuracy.

## Design Principles

- Evidence-based reasoning
- Historical context awareness
- Verification of outdated assumptions
- Human oversight in operational decisions
- Transparent distinction between recorded outcomes and independently verified results
- Adaptive use of available operational capabilities

## Current Limitations

- Intelligence quality depends on the completeness and reliability of available operational records.
- Historical similarity does not establish causation or guarantee future outcomes.
- Machine learning classification requires further evaluation on larger and more diverse datasets.
- AI-generated investigation findings require human review.
- The current implementation uses a local SQLite database.

## Future Development

Potential areas for further development include:

- More advanced temporal reasoning.
- Improved historical evidence retrieval.
- Expanded machine learning evaluation.
- Additional agent collaboration.
- Integration with external operational data sources.
- More advanced adaptive capability discovery.

## Responsible Use

CONTINUITY is a decision-support system, not an autonomous operational controller.

Its recommendations and investigation findings should be reviewed and verified by responsible human operators before operational action.

---

**CONTINUITY — From operational records to adaptive intelligence.**