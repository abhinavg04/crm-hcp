from sqlmodel import SQLModel, Field
from typing import Optional
from datetime import datetime

class Interaction(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    hcp_name: str # Simplified for now
    interaction_type: str
    date: str
    time: str
    attendees: Optional[str] = None
    topics_discussed: Optional[str] = None
    materials_shared: Optional[str] = None # Store as comma-separated or JSON string
    samples_distributed: Optional[str] = None
    sentiment: Optional[str] = None
    outcomes: Optional[str] = None
    follow_up_actions: Optional[str] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)
    


class Hcp(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    specialty: Optional[str] = None
    kols_level: Optional[int] = None
    decile_rank: Optional[int] = None
