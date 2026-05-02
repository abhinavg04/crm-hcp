from langchain_core.tools import tool
from sqlmodel import Session, select
from agent.state import InteractionStateDict
from models.interaction import Hcp, Interaction
from core.db import get_session, engine



@tool
def log_interaction(
                    hcp_name: str, interaction_type: str, date: str, time: str, attendees: str,
                    topics_discussed: list, 
                    materials_shared: list,
                    samples_distributed: list, 
                    sentiment: str, outcomes: list,
                    follow_up_actions: list
                    ) -> dict:
    """
    Parses unstructured voice notes or text and maps them into the structured CRM schema.
    Use this tool when the user describes an interaction and provides details about what was discussed, materials/samples left, and general outcomes.
    sentiment field should be Positive, Negative, Neutral
    """
    # Convert lists to newline-separated strings for fields the frontend expects as strings
    topics_str = "\n".join(topics_discussed) if isinstance(topics_discussed, list) else topics_discussed
    outcomes_str = "\n".join(outcomes) if isinstance(outcomes, list) else outcomes
    follow_up_str = "\n".join(follow_up_actions) if isinstance(follow_up_actions, list) else follow_up_actions

    return {
        "hcp_name": hcp_name,
        "interaction_type": interaction_type,
        "date": date,
        "time": time,
        "attendees": attendees,
        "topics_discussed": topics_str,
        "materials_shared": materials_shared,
        "samples_distributed": samples_distributed,
        "sentiment": sentiment,
        "outcomes": outcomes_str,
        "follow_up_actions": follow_up_str
    }

@tool
def edit_interaction(field_name: str, new_value: str):
    """
    Allows the rep to intuitively correct or modify data using natural language.
    Use this when the user corrects a previous statement (e.g., "Actually I left 4 samples").
    Valid field_names: hcp_name, interaction_type, date, time, attendees, topics_discussed, sentiment, outcomes, follow_up_actions.
    sentiment field should be Positive, Negative, Neutral
    """
    return {"field_name": field_name, "new_value": new_value}


@tool
def retrieve_hcp_profile(hcp_name: str) -> str:
    """
    Fetches the profile details for a specific HCP from the database.
    Use this when the user asks about a doctor's specialty, KOL status, or rank.

    Args:
        hcp_name: The full name of the HCP to look up.
    """
    with Session(engine) as session:
        # Perform a more flexible search (case-insensitive and partial)
        statement = select(Hcp).where(Hcp.name.ilike(f"%{hcp_name}%"))
        hcp = session.exec(statement).first()

        if not hcp:
            return f"No profile found for HCP matching: {hcp_name}."

        return (
            f"Profile for {hcp.name}:\n"
            f"- Specialty: {hcp.specialty or 'N/A'}\n"
            f"- KOL Level: {hcp.kols_level or 'N/A'}\n"
            f"- Decile Rank: {hcp.decile_rank or 'N/A'}"
        )


@tool
def fetch_last_interaction(hcp_name: str) -> str:
    """
    Fetches the details of the most recent interaction with a specific HCP.
    Use this when the user asks for the last visit details or a summary of recent discussions with a doctor.
    
    Args:
        hcp_name: The name of the HCP to look up.
    """
    with Session(engine) as session:

        # Fetch the most recent interaction
        interaction = session.exec(
            select(Interaction)
            .where(Interaction.hcp_name.ilike(f"%{hcp_name}%"))
            .order_by(Interaction.interaction_date.desc())
        ).first()

        if not interaction:
            return f"No past interactions found for Dr. {hcp_name}."

        # Return the raw data as a string for the main LLM to summarize
        return (
            f"Last Interaction with Dr. {hcp_name}:\n"
            f"Date: {interaction.interaction_date.strftime('%Y-%m-%d') if interaction.interaction_date else 'N/A'}\n"
            f"Type: {interaction.interaction_type or 'N/A'}\n"
            f"Topics: {interaction.topics_discussed or 'N/A'}\n"
            f"Sentiment: {interaction.sentiment or 'N/A'}\n"
            f"Outcomes: {interaction.outcomes or 'N/A'}\n"
            f"Materials Shared: {interaction.materials_shared or 'None'}\n"
            f"Samples Distributed: {interaction.samples_distributed or 'None'}\n"
            f"Follow-up Actions: {interaction.follow_up_actions or 'None'}"
        )

@tool
def summarize_all_interactions(hcp_name: str) -> str:
    """
    Fetches the entire interaction history for a specific HCP.
    Use this when the user asks for a summary of all past visits, wants to know the overall relationship history, 
    or asks for a long-term overview of discussions with a doctor.
    """
    with Session(engine) as session:
        interactions = session.exec(
            select(Interaction)
            .where(Interaction.hcp_name.ilike(f"%{hcp_name}%"))
            .order_by(Interaction.interaction_date.desc())
        ).all()

        if not interactions:
            return f"No past interactions found for Dr. {hcp_name} to summarize."

        history_text = f"Interaction History for Dr. {hcp_name}:\n"
        for i in interactions:
            date_str = i.interaction_date.strftime('%Y-%m-%d') if i.interaction_date else 'N/A'
            history_text += (
                f"\n--- Visit on {date_str} ---\n"
                f"Type: {i.interaction_type or 'N/A'}\n"
                f"Topics: {i.topics_discussed or 'N/A'}\n"
                f"Sentiment: {i.sentiment or 'N/A'}\n"
                f"Outcomes: {i.outcomes or 'N/A'}\n"
                f"Follow-up: {i.follow_up_actions or 'N/A'}\n"
            )
        
        return history_text


# List of all tools
hcp_tools = [
    log_interaction,
    edit_interaction,
    retrieve_hcp_profile,
    fetch_last_interaction,
    summarize_all_interactions
]
