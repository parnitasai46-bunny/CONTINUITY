import json
import os

from strands import Agent, tool
from strands.models.gemini import GeminiModel

from core.database import get_all_records
from intelligence.failure_memory import analyze_failure_history
from intelligence.context_engine import reconstruct_context
from intelligence.outcome_memory import (
    find_related_outcomes,
    get_all_recorded_outcomes
)


@tool
def retrieve_continuity_evidence(report: str) -> str:
    """
    Retrieve operational records, recurring failure patterns,
    and related historical intervention outcomes for a situation.

    Use this tool before analysing an operational report.
    It retrieves evidence but does not execute interventions.
    """

    records = get_all_records()

    failure_patterns = analyze_failure_history(records)

    context_insights = reconstruct_context(records)

    temporal_insights = [
        item for item in context_insights
        if item["category"] == "TEMPORAL VERIFICATION"
    ]

    historical_outcomes = find_related_outcomes(report)

    all_recorded_outcomes = get_all_recorded_outcomes()

    evidence = {
        "operational_records": [
            {
                "record_id": row[0],
                "record_type": row[1],
                "description": row[2],
                "source": row[3],
                "timestamp": row[4],
                "status": row[5]
            }
            for row in records
        ],
        "recurring_failure_patterns": failure_patterns,
        "temporal_insights": temporal_insights,
        "historical_outcomes": {
            "total_recorded": len(all_recorded_outcomes),
            "all_recorded": all_recorded_outcomes,
            "relevant_matches": historical_outcomes
         }
    }

    return json.dumps(evidence, indent=2)


def create_continuity_agent():

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError(
            "GEMINI_API_KEY environment variable is not configured."
        )

    model = GeminiModel(
        client_args={"api_key": api_key},
        model_id="gemini-2.5-flash",
        params={
            "temperature": 0.2,
            "max_output_tokens": 1500
        }
    )

    agent = Agent(
        model=model,
        tools=[retrieve_continuity_evidence],
        system_prompt="""
        You are the CONTINUITY operational intelligence agent.

        Your responsibility is to investigate operational situations
        using retrieved evidence.

        Rules:

        1. Always retrieve evidence before analysing a report.

        2. Use only retrieved records when stating operational facts.

        3. Never invent record IDs, timestamps, sources,
           historical outcomes or operational events.

        4. Distinguish confirmed facts, possible patterns,
           and unverified hypotheses.

        5. Never present a suspected relationship as a confirmed
           dependency or causal relationship.

        6. Clearly identify missing or insufficient evidence.

        7. Historical similarity is supporting evidence only.
           It does not prove that an intervention will succeed.

        8. Provide practical verification recommendations.

        9. Require human verification before operational action.

        10. Never execute interventions or modify operational records.

        11. If retrieved evidence does not support a conclusion,
            explicitly state that the conclusion cannot be established.

        12. Distinguish the total number of recorded historical outcomes
            from the number of relevant matches.

        13. Never claim that historical outcomes are absent when
            the database contains recorded outcomes.

        14. If no relevant matches are found, explicitly say that
            historical outcomes exist but no relevant matches were found.

        15. Treat recorded outcome labels as database-reported results,
            not independently verified proof of success.

        16. Always inspect temporal_insights when analysing a report.

        17. Treat records marked "Due for verification" as outstanding
            verification requirements, not confirmed failures.

        18. Never assume that an expected delivery, scheduled event,
            or planned action actually occurred without confirmation.

        19. Clearly identify the record ID and expected date when
            reporting an outdated operational estimate.

        20. When reporting numerical values, similarity scores,
            record counts or dates from retrieved evidence,
            reproduce the exact retrieved values. Never recalculate,
            approximate or substitute them.

        21. The historical_outcomes object contains authoritative
            retrieval results. Never independently decide whether
            a historical outcome is relevant.

        22. Report the number of relevant matches using the length
            of historical_outcomes.relevant_matches.

        23. If relevant_matches contains one or more entries,
            report those entries. Never claim there are zero matches.

        24. Preserve the exact similarity score and matched keywords
            returned by the retrieval tool.

        25. Do not confuse all_recorded outcomes with relevant_matches.
            """
            )
    return agent