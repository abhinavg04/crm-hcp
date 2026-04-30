from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session
from models.interaction import Interaction
from core.db import get_session
import json

router = APIRouter(prefix="/interactions", tags=["Interactions"])

@router.post("/save")
async def save_interaction(data: dict, session: Session = Depends(get_session)):
    try:
        # Map frontend data to model
        # Frontend uses camelCase, Model uses snake_case (mostly)
        interaction = Interaction(
            hcp_name=data.get("hcpName"),
            interaction_type=data.get("interactionType"),
            date=data.get("date"),
            time=data.get("time"),
            attendees=data.get("attendees"),
            topics_discussed=data.get("topicsDiscussed"),
            materials_shared=json.dumps(data.get("materialsShared", [])),
            samples_distributed=json.dumps(data.get("samplesDistributed", [])),
            sentiment=data.get("sentiment"),
            outcomes=data.get("outcomes"),
            follow_up_actions=data.get("followUpActions")
        )
        
        session.add(interaction)
        session.commit()
        session.refresh(interaction)
        
        return {"success": True, "id": interaction.id}
    except Exception as e:
        session.rollback()
        raise HTTPException(status_code=500, detail=str(e))
