from langchain_core.tools import tool
from sqlmodel import Session, select
from agent.state import InteractionStateDict
from models.interaction import Hcp
from core.db import get_session,engine


@tool
def log_interaction(topics_discussed: list, 
                    materials_shared: list,
                    samples_distributed: list, 
                    sentiment: str, outcomes: list,
                    ) -> dict:
    """
    Parses unstructured voice notes or text and maps them into the structured CRM schema.
    Use this tool when the user describes an interaction and provides details about what was discussed, materials/samples left, and general outcomes.
    """
    # In a real implementation, this would update the state directly or return structured data for the graph to update.
    return {
        "topics_discussed": topics_discussed,
        "materials_shared": materials_shared,
        "samples_distributed": samples_distributed,
        "sentiment": sentiment,
        "outcomes": outcomes,
    }

@tool
def edit_interaction(field_name: str, new_value: str):
    """
    Allows the rep to intuitively correct or modify data using natural language.
    Use this when the user corrects a previous statement (e.g., "Actually I left 4 samples").
    Valid field_names: hcp_name, interaction_type, date, time, attendees, topics_discussed, sentiment, outcomes, follow_up_actions.
    """
    return {"field_name": field_name, "new_value": new_value}


@tool
def retrieve_hcp_profile(hcp_name: str) -> str:
    """
    Fetch HCP profile details from the database.
    Use this when the user asks about the doctor's history, KOL status, or prescribing habits.
    """
    with Session(engine) as session:
            statement = select(Hcp).where(Hcp.name == hcp_name)
            hcp = session.exec(statement).first()

            if not hcp:
                return f"No profile found for {hcp_name}."

            return (
                f"Retrieved profile for {hcp.name}: "
                f"Specialty: {hcp.specialty or 'N/A'}, "
                f"KOL Level: {hcp.kols_level or 'N/A'}, "
                f"Decile Rank: {hcp.decile_rank or 'N/A'}."
            )
@tool
def schedule_followup_action(action_description: str, date_str: str):
    """
    Translates conversational commitments into actionable calendar events and CRM tasks.
    Use this tool when the rep mentions needing to follow up with the doctor or send an email on a specific date.
    """
    return f"Scheduled task: '{action_description}' for {date_str}."

@tool
def request_medinfo_support(hcp_name: str, query: str):
    """
    Triggers a compliant workflow to the Medical Science Liaison (MSL) or Medical Information team.
    Use this ONLY when the HCP asks an off-label question or requires complex clinical data that a commercial rep cannot legally provide.
    """
    return f"Escalated medical query '{query}' from {hcp_name} to MedInfo team."

# List of all tools
hcp_tools = [
    log_interaction,
    edit_interaction,
    retrieve_hcp_profile,
    schedule_followup_action,
    request_medinfo_support
]
