from pydantic import BaseModel
from typing import Optional, List

class ChatRequest(BaseModel):
    message: str
    session_id: str
    current_state: dict

class ChatResponse(BaseModel):
    response_text: str
    updated_state: dict
