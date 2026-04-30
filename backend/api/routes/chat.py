from fastapi import APIRouter
from schemas.chat import ChatRequest, ChatResponse
from agent.graph import app as graph_app
from langchain_core.messages import HumanMessage, ToolMessage
import json

router = APIRouter(prefix="/chat", tags=["Chat"])

@router.post("", response_model=ChatResponse)
async def chat_interaction(request: ChatRequest):
    # Parse the incoming frontend state to fit our InteractionStateDict
    state_data = request.current_state or {}
    
    # We pass the current state so the LLM has context if needed (e.g. injected in a system prompt, 
    # but here we just pass it along so we can update it)
    initial_state = {
        "messages": [HumanMessage(content=request.message)],
        "interaction_data": {
            "hcp_name": state_data.get("hcpName"),
            "interaction_type": state_data.get("interactionType"),
            "date": state_data.get("date"),
            "time": state_data.get("time"),
            "attendees": state_data.get("attendees"),
            "topics_discussed": state_data.get("topicsDiscussed"),
            "materials_shared": state_data.get("materialsShared", []),
            "samples_distributed": state_data.get("samplesDistributed", []),
            "sentiment": state_data.get("sentiment"),
            "outcomes": state_data.get("outcomes"),
            "follow_up_actions": state_data.get("followUpActions")
        }
    }
    
    final_state = graph_app.invoke(initial_state)
    response_msg = final_state["messages"][-1].content
    updated_interaction_data = final_state["interaction_data"].copy()

    # Naively parse any ToolMessages in the final state to update our InteractionData
    # In a production LangGraph, this would be handled via Reducers on the state.
    for msg in final_state["messages"]:
        if isinstance(msg, ToolMessage):
            try:
                tool_output = json.loads(msg.content) if isinstance(msg.content, str) and msg.content.startswith("{") else {}
                if msg.name == "log_interaction":
                    for k, v in tool_output.items():
                        if v is not None and v != "":
                            updated_interaction_data[k] = v
                elif msg.name == "edit_interaction":
                    field = tool_output.get("field_name")
                    val = tool_output.get("new_value")
                    if field in updated_interaction_data:
                        updated_interaction_data[field] = val
                elif msg.name == "schedule_followup_action":
                    # Append to follow_up_actions
                    current = updated_interaction_data.get("follow_up_actions") or ""
                    updated_interaction_data["follow_up_actions"] = current + "\n" + msg.content if current else msg.content
            except Exception:
                pass
                
    # Map back to frontend camelCase keys
    frontend_updated_state = {
        "hcpName": updated_interaction_data.get("hcp_name"),
        "interactionType": updated_interaction_data.get("interaction_type"),
        "date": updated_interaction_data.get("date"),
        "time": updated_interaction_data.get("time"),
        "attendees": updated_interaction_data.get("attendees"),
        "topicsDiscussed": updated_interaction_data.get("topics_discussed"),
        "materialsShared": updated_interaction_data.get("materials_shared", []),
        "samplesDistributed": updated_interaction_data.get("samples_distributed", []),
        "sentiment": updated_interaction_data.get("sentiment"),
        "outcomes": updated_interaction_data.get("outcomes"),
        "followUpActions": updated_interaction_data.get("follow_up_actions")
    }
    
    # Remove None values so Redux doesn't get messed up
    frontend_updated_state = {k: v for k, v in frontend_updated_state.items() if v is not None}
    
    return ChatResponse(
        response_text=response_msg,
        updated_state=frontend_updated_state
    )
