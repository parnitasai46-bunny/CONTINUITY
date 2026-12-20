# CONTINUITY
### The Adaptive Operational Intelligence Engine

**Hackathon:** Winter Hacks 2026 — WeMakeDevs × AWS Builder Center  
**Team:** Individual Project

## 1. The Problem

Operational disruptions rarely happen in isolation. A delayed replacement component, recurring equipment interruptions, electricity outages, and unresolved maintenance issues can combine to disrupt essential operations.

However, operational information is often scattered across reports and records. Teams may lose historical context, repeat unsuccessful interventions, overlook dependencies, or make decisions based on assumptions that have not been verified.

These challenges become especially important during winter, when interruptions to essential equipment, utilities, and services can have wider operational consequences.

CONTINUITY addresses this problem by helping teams reconstruct operational context, identify risks, learn from previous interventions, and make better-informed decisions.

## 2. What We Built

CONTINUITY is an adaptive operational intelligence engine that transforms operational reports and historical records into structured evidence for decision-making.

Its core capabilities include:

- **Context Reconstruction:** Connects operational reports and records to rebuild the history of an ongoing situation.
- **Temporal Verification:** Identifies time-sensitive assumptions and highlights events that require verification.
- **Failure Memory:** Retains information about previous failures and interventions to support future decisions.
- **Decision Lifeline:** Connects current operational situations with relevant historical decisions and outcomes.
- **Intelligent Report Classification:** Classifies incoming reports using a machine-learning pipeline.
- **Intervention Management:** Tracks operational interventions and their progress.
- **Outcome Tracking:** Records intervention outcomes and uses historical results to support operational learning.
- **Capability Discovery and Transformation:** Identifies potential operational capabilities and opportunities to adapt existing resources.
- **Dependency and Risk Intelligence:** Examines relationships between operational activities and propagates relevant risks.
- **AI Investigation Agent:** Uses an AI agent to investigate reports and retrieve supporting historical evidence.

The application provides an interactive Streamlit dashboard backed by a local SQLite database.

## 3. AWS Integration

CONTINUITY integrates **Strands Agents**, an open-source agent framework from AWS, to implement its AI investigation workflow.

The agent uses tools to retrieve operational records, historical outcomes, failure patterns, and temporal insights. It then uses the retrieved evidence to produce an investigation summary.

**Google Gemini 2.5 Flash** is used as the model provider through the Strands Agents integration.

The distinction is important: Strands Agents is the AWS open-source component, while Gemini provides the language model.

The project currently runs locally and does not depend on paid AWS cloud infrastructure or claim an AWS-hosted deployment.

## 4. Technology Stack

- Python 3.14
- Streamlit
- SQLite
- Pandas
- Scikit-learn
- AWS Strands Agents
- Google Gemini 2.5 Flash

## 5. Testing and Evaluation

The project includes 18 test modules covering its database, context reconstruction, failure memory, decision intelligence, report classification, risk intelligence, outcome memory, and other components.

All 18 test modules were executed individually and passed during development.

The report-classification model achieved approximately **69.57% accuracy on a 23-sample test set**. This is an initial evaluation on a small dataset, not a claim of production-level performance.

## 6. What Makes CONTINUITY Different?

CONTINUITY is designed to go beyond displaying operational information.

It connects current events with historical evidence, identifies assumptions that need verification, examines dependencies, and uses recorded intervention outcomes to support future decisions.

Its goal is to help operational teams understand not only what is happening, but also what led to the situation, what remains uncertain, and what deserves attention next.

## 7. Future Scope

Future development could include:

- Integration with live operational data sources.
- More advanced predictive models.
- Multi-agent investigation workflows.
- Additional local and cloud deployment options.
- Improved evaluation using larger and more diverse datasets.

## 8. Development Tools and Acknowledgements

- **AI coding assistance:** ChatGPT.
- **Agent framework:** AWS Strands Agents.
- **Language model:** Google Gemini 2.5 Flash.
- **Application and testing:** Python open-source ecosystem.

CONTINUITY was developed as an individual project for Winter Hacks 2026.