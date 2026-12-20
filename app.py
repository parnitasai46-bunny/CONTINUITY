import streamlit as st
import pandas as pd
import hashlib
import os

from intelligence.report_classifier import classify_report
from uuid import uuid4
from intelligence.outcome_memory import find_related_outcomes
from intelligence.capability_discovery import discover_capabilities
from intelligence.capability_transform import find_transformations

from core.database import (
    initialize_database,
    add_record,
    get_all_records,
    save_intervention,
    get_all_interventions,
    update_intervention_status,
    save_intervention_outcome,
    get_intervention_outcomes
)
from core.models import OperationalRecord

from intelligence.context_engine import reconstruct_context
from intelligence.failure_memory import analyze_failure_history
from intelligence.decision_lifeline import evaluate_decisions

from datetime import datetime


# -----------------------------
# PAGE CONFIGURATION
# -----------------------------

st.set_page_config(
    page_title="CONTINUITY",
    page_icon="🔄",
    layout="wide"
)

initialize_database()


# -----------------------------
# DEMO DATA
# -----------------------------

def load_demo_data():

    records = [
        ("INC001", "incident",
         "Pump interruptions reported repeatedly.",
         "Facility report", "2026-12-18T09:00:00", "Open"),

        ("MNT001", "maintenance",
         "Previous pump interruption recorded.",
         "Maintenance log", "2026-12-18T10:00:00", "Completed"),

        ("INV001", "inventory",
         "Replacement component unavailable.",
         "Inventory system", "2026-12-19T11:00:00", "Unavailable"),

        ("PLN001", "plan",
         "Replacement component expected tomorrow.",
         "Operations team", "2026-12-19T12:00:00", "Active"),

        ("OBS001", "observation",
         "Equipment interruption continues.",
         "Facility observation", "2026-12-19T13:00:00", "Active")
    ]

    for item in records:

        record = OperationalRecord(
            record_id=item[0],
            record_type=item[1],
            description=item[2],
            source=item[3],
            timestamp=datetime.fromisoformat(item[4]),
            status=item[5]
        )

        add_record(record)

# -----------------------------
# ML REPORT CLASSIFICATION
# -----------------------------

st.divider()

st.header("4. Intelligent Report Classification")

st.write(
    "Submit a new operational report. "
    "CONTINUITY will classify it using its trained ML pipeline."
)

with st.form("report_form"):

    report = st.text_area(
        "Describe the operational situation",
        placeholder="Example: Electricity supply interrupted in the facility."
    )

    submitted = st.form_submit_button("Analyse Report")

    if submitted:

        if not report.strip():

            st.warning("Please enter a report.")

        else:

            prediction = classify_report(report)

            st.session_state["pending_report"] = report
            st.session_state["pending_prediction"] = prediction


# Display prediction outside the form

if "pending_report" in st.session_state:

    st.success("Report analysed successfully!")

    st.metric(
        "Predicted Category",
        st.session_state["pending_prediction"]
    )

    st.write("Report:", st.session_state["pending_report"])

    # -----------------------------
    # HISTORICAL OUTCOME INTELLIGENCE
    # -----------------------------

    st.subheader("Historical Outcome Intelligence")

    historical_matches = find_related_outcomes(
        st.session_state["pending_report"]
    )

    if historical_matches:

        st.write(
            "CONTINUITY found potentially related historical evidence."
        )

        for match in historical_matches:

            with st.expander(
                f"{match['title']} | {match['outcome']}"
            ):

                st.write("Previous reason:", match["reason"])

                st.write(
                    "Historical outcome:",
                    match["description"]
                )

                st.write(
                    "Similarity score:",
                    match["similarity"]
                )

                st.write(
                    "Matching keywords:",
                    ", ".join(match["matched_keywords"])
                )

                if match["similarity"] < 0.20:

                    st.warning(
                        "Weak keyword overlap. "
                        "Treat this as limited historical evidence."
                    )

                else:

                    st.info(
                        "Keyword overlap detected. "
                        "Verify that the situations are genuinely comparable."
                    )

    else:

        st.info(
            "No related historical outcomes found. "
            "CONTINUITY has insufficient historical evidence."
        )

    if st.button("Save Report to CONTINUITY"):

        record = OperationalRecord(
            record_id=str(uuid4())[:8],
            record_type="incident",
            description=st.session_state["pending_report"],
            source="ML Report Submission",
            timestamp=datetime.now(),
            status="Open"
        )

        add_record(record)

        del st.session_state["pending_report"]
        del st.session_state["pending_prediction"]

        st.success("Report saved successfully!")

        st.rerun()

# -----------------------------
# HEADER
# -----------------------------

st.title("🔄 CONTINUITY")

st.subheader("The Adaptive Operational Intelligence Engine")

st.write(
    "Understand changing situations, discover recurring problems, "
    "and adapt operational decisions."
)

st.divider()


# -----------------------------
# LOAD RECORDS
# -----------------------------

if st.button("Load Demo Scenario"):

    load_demo_data()

    st.success("Demo scenario loaded!")
    st.rerun()


records = get_all_records()

if not records:

    st.info("Load the demo scenario to begin exploring CONTINUITY.")

    st.stop()


# -----------------------------
# OVERVIEW
# -----------------------------

st.header("Operational Overview")

col1, col2, col3 = st.columns(3)

col1.metric("Total Records", len(records))

col2.metric(
    "Incident Records",
    sum(1 for r in records if r[1] == "incident")
)

col3.metric(
    "Active Plans",
    sum(1 for r in records if r[1] == "plan")
)


# -----------------------------
# RAW RECORDS
# -----------------------------

st.header("Operational Records")

df = pd.DataFrame(
    records,
    columns=[
        "ID", "Type", "Description",
        "Source", "Timestamp", "Status"
    ]
)

st.dataframe(df, width="stretch")


# -----------------------------
# CONTEXT RECONSTRUCTION
# -----------------------------

st.divider()

st.header("1. Context Reconstruction")

insights = reconstruct_context(records)

temporal_insights = [
    item for item in insights
    if item["category"] == "TEMPORAL VERIFICATION"
]

if temporal_insights:

    st.subheader("⏳ Temporal Verification Alerts")

    for alert in temporal_insights:

        st.warning(alert["message"])

        st.write("Status:", alert["status"])

        st.write("Evidence:")

        for evidence in alert["evidence"]:
            st.write(f"- {evidence}")

        st.caption(alert["confidence"])

for insight in insights:

    with st.expander(insight["category"], expanded=True):

        st.write(insight["message"])

        st.write("Evidence:")

        for evidence in insight["evidence"]:
            st.write(f"- {evidence}")

        st.caption(f"Confidence: {insight['confidence']}")


# -----------------------------
# FAILURE MEMORY
# -----------------------------

st.divider()

st.header("2. Failure Memory")

patterns = analyze_failure_history(records)

if patterns:

    for pattern in patterns:

        st.warning(pattern["message"])

        for evidence in pattern["evidence"]:
            st.write(
                f"- {evidence['record_id']}: "
                f"{evidence['description']}"
            )

else:

    st.info("No recurring patterns identified.")


# -----------------------------
# DECISION LIFELINE
# -----------------------------

st.divider()

st.header("3. Decision Lifeline")

interventions = evaluate_decisions(records)

if interventions:

    for intervention in interventions:

        st.warning(intervention["title"])

        st.write("Reason:", intervention["reason"])
        st.write("Priority:", intervention["priority"])
        st.write("Owner:", intervention["owner"])
        st.write("Dependency:", intervention["dependency"])
        st.write("Status:", intervention["status"])

else:

    st.success("No conflicting plan dependencies detected.")


st.divider()

st.caption(
    "CONTINUITY | Stage 1 Prototype | "
    "Demo records are simulated."
)

# -----------------------------
# INTERVENTION MANAGEMENT
# -----------------------------

st.divider()

st.header("5. Intervention Management")

st.write(
    "Save generated interventions, assign responsibility, "
    "and monitor their progress."
)

# Save generated interventions

if interventions:

    st.subheader("Newly Generated Interventions")

    for index, intervention in enumerate(interventions):

        with st.container(border=True):

            st.write(intervention["title"])
            st.write(intervention["reason"])
            st.write("Priority:", intervention["priority"])
            st.write("Owner:", intervention["owner"])
            st.write("Dependency:", intervention["dependency"])

            intervention_key = hashlib.sha256(
                (
                    intervention["title"]
                    + intervention["reason"]
                    + intervention["dependency"]
                ).encode()
            ).hexdigest()[:12]

            if st.button(
                "Save Intervention",
                key=f"save_{intervention_key}"
            ):

                save_intervention(
                    intervention_key,
                    intervention
                )

                st.success("Intervention saved!")
                st.rerun()


# Display saved interventions

st.subheader("Saved Intervention Records")

saved_interventions = get_all_interventions()

if saved_interventions:

    for item in saved_interventions:

        intervention_id = item[0]

        with st.expander(
            f"{item[1]} | {item[6]}",
            expanded=False
        ):

            st.write("Reason:", item[2])
            st.write("Priority:", item[3])
            st.write("Owner:", item[4])
            st.write("Dependency:", item[5])

            current_status = item[6]

            statuses = [
                "Pending",
                "In Progress",
                "Blocked",
                "Completed"
            ]

            selected_status = st.selectbox(
                "Update intervention status",
                statuses,
                index=statuses.index(current_status),
                key=f"status_{intervention_id}"
            )

            if st.button(
                "Update Status",
                key=f"update_{intervention_id}"
            ):

                update_intervention_status(
                    intervention_id,
                    selected_status
                )

                st.success("Status updated!")
                st.rerun()

else:

    st.info("No interventions have been saved yet.")

# -----------------------------
# OUTCOME TRACKING
# -----------------------------

st.divider()

st.header("6. Intervention Outcome Tracking")

st.write(
    "Record what happened after an intervention "
    "and evaluate whether the situation improved."
)

saved_interventions = get_all_interventions()

if saved_interventions:

    st.subheader("Record an Outcome")

    for item in saved_interventions:

        intervention_id = item[0]
        intervention_title = item[1]
        intervention_status = item[6]

        with st.expander(
            f"{intervention_title} | {intervention_status}"
        ):

            if intervention_status == "Completed":

                with st.form(
                    key=f"outcome_form_{intervention_id}"
                ):

                    outcome = st.selectbox(
                        "Observed result",
                        [
                            "Improved",
                            "Unchanged",
                            "Worsened"
                        ]
                    )

                    description = st.text_area(
                        "Describe what happened"
                    )

                    submitted = st.form_submit_button(
                        "Save Outcome"
                    )

                    if submitted:

                        if not description.strip():

                            st.warning(
                                "Please describe the observed outcome."
                            )

                        else:

                            save_intervention_outcome(
                                str(uuid4()),
                                intervention_id,
                                outcome,
                                description
                            )

                            st.success("Outcome recorded!")
                            st.rerun()

            else:

                st.info(
                    "Mark this intervention as Completed "
                    "before recording its final outcome."
                )

            # Display previously recorded outcomes

            outcomes = get_intervention_outcomes(
                intervention_id
            )

            if outcomes:

                st.subheader("Recorded Outcomes")

                for result in outcomes:

                    st.write("Result:", result[2])
                    st.write("Description:", result[3])
                    st.caption("Observed: " + result[4])

else:

    st.info("No interventions available.")

# -----------------------------
# OPERATIONAL LEARNING SUMMARY
# -----------------------------

st.divider()

st.header("7. Operational Learning Summary")

st.write(
    "Review historical intervention outcomes "
    "to understand how previous actions performed."
)

all_outcomes = get_intervention_outcomes()

if all_outcomes:

    improved = sum(1 for x in all_outcomes if x[2] == "Improved")
    unchanged = sum(1 for x in all_outcomes if x[2] == "Unchanged")
    worsened = sum(1 for x in all_outcomes if x[2] == "Worsened")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Evaluated", len(all_outcomes))
    col2.metric("Improved", improved)
    col3.metric("Unchanged", unchanged)
    col4.metric("Worsened", worsened)

    st.subheader("Historical Outcome Evidence")

    for result in all_outcomes:

        with st.expander(
            f"{result[2]} | Intervention: {result[1]}"
        ):

            st.write("Observation:", result[3])
            st.caption(f"Recorded: {result[4]}")

else:

    st.info(
        "No historical outcomes available yet. "
        "Complete interventions and record their outcomes "
        "to build operational evidence."
    )

# -----------------------------
# CAPABILITY DISCOVERY + TRANSFORMATION
# -----------------------------

st.divider()

st.header("8. Capability Discovery & Transformation")

st.write(
    "CONTINUITY examines operational records to discover "
    "potentially available capabilities and explore how "
    "they could address unmet operational needs."
)

st.caption(
    "Discovered capabilities are evidence-based candidates, "
    "not confirmed availability. Verification is required."
)

# CAPABILITY DISCOVERY

st.subheader("A. Discovered Capabilities")

discovered_capabilities = discover_capabilities(records)

if discovered_capabilities:

    for capability in discovered_capabilities:

        with st.expander(
            capability["capability"]
        ):

            st.write("Record ID:", capability["record_id"])
            st.write("Source:", capability["source"])
            st.write("Timestamp:", capability["timestamp"])
            st.write("Record status:", capability["record_status"])

            st.write(
                "Matched keywords:",
                ", ".join(capability["matched_keywords"])
            )

            st.warning("Verification required.")

else:

    st.info(
        "No potential capabilities discovered "
        "from the current operational records."
    )


# CAPABILITY TRANSFORMATION

st.divider()

st.subheader("B. Explore Capability Transformations")

with st.form("integrated_transformation_form"):

    unmet_need = st.text_area(
        "Describe the unmet operational need",
        placeholder="Example: Replacement equipment component unavailable."
    )

    submitted = st.form_submit_button(
        "Discover Potential Transformations"
    )

    if submitted:

        if not unmet_need.strip():

            st.warning("Please describe the unmet need.")

        elif not discovered_capabilities:

            st.warning(
                "No potential capabilities are available "
                "for transformation analysis."
            )

        else:

            capability_descriptions = [
                item["capability"]
                for item in discovered_capabilities
            ]

            transformation_results = find_transformations(
                unmet_need,
                capability_descriptions
            )

            st.session_state["integrated_transformations"] = (
                transformation_results
            )

            st.session_state["transformation_evidence"] = {
                item["capability"]: item
                for item in discovered_capabilities
            }


# DISPLAY RESULTS

if "integrated_transformations" in st.session_state:

    results = st.session_state["integrated_transformations"]

    evidence_map = st.session_state["transformation_evidence"]

    st.subheader("C. Potential Transformation Results")

    if results:

        for result in results:

            evidence = evidence_map[result["capability"]]

            with st.container(border=True):

                st.write(
                    "**Available capability candidate:**",
                    result["capability"]
                )

                st.write(
                    "**Proposed transformation:**",
                    result["suggestion"]
                )

                st.write(
                    "**Supporting record:**",
                    evidence["record_id"]
                )

                st.write(
                    "**Original source:**",
                    evidence["source"]
                )

                st.write(
                    "**Matched need keywords:**",
                    ", ".join(result["matched_need"])
                )

                st.write(
                    "**Matched capability keywords:**",
                    ", ".join(result["matched_capability"])
                )

                st.warning(
                    "Verify actual availability and suitability "
                    "before acting on this proposal."
                )

    else:

        st.info(
            "No matching transformations found "
            "for the discovered capabilities."
        )

# ==========================================
# AI INVESTIGATION — AWS STRANDS AGENT
# ==========================================

st.divider()

st.header("AI Investigation")
st.caption(
    "Powered by AWS Strands Agents and Google Gemini. "
    "Investigate operational situations using existing CONTINUITY evidence."
)

st.info(
    "The AI agent retrieves operational records, "
    "analyses recurring failures and examines historical outcomes. "
    "It does not execute operational interventions."
)

investigation_report = st.text_area(
    "Describe the operational situation",
    placeholder=(
        "Example: Pump interruptions are continuing, "
        "and the replacement component is unavailable."
    ),
    height=120,
    key="ai_investigation_report"
)

if st.button("Investigate Situation", type="primary"):

    if not investigation_report.strip():

        st.warning("Please describe an operational situation.")

    elif not os.getenv("GEMINI_API_KEY"):

        st.error("Gemini API key is not configured.")

    else:

        try:

            from agents.continuity_agent import create_continuity_agent

            with st.spinner(
                "Retrieving evidence and investigating the situation..."
            ):

                agent = create_continuity_agent()

                response = agent(
                    investigation_report.strip()
                )

            st.subheader("Investigation Results")

            st.markdown(str(response))

            st.success(
                "Investigation completed. "
                "All proposed actions require human verification."
            )

        except Exception as error:

            st.error(
                f"Investigation failed: {error}"
            )