from sqlmodel import SQLModel, Field, Relationship
from typing import Optional, List
from datetime import datetime

class Interaction(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    hcp_id: Optional[int] = Field(default=None, foreign_key="hcp.id")
    hcp_name: Optional[str] = None
    interaction_type: Optional[str] = None
    interaction_date: datetime = Field(default_factory=datetime.now)
    time: Optional[str] = None
    attendees: Optional[str] = None
    topics_discussed: Optional[str] = None
    materials_shared: Optional[str] = None # Store as comma-separated or JSON string
    samples_distributed: Optional[str] = None
    sentiment: Optional[str] = None
    outcomes: Optional[str] = None
    follow_up_actions: Optional[str] = None
    created_at: datetime = Field(default_factory=datetime.now)
    
    hcp: Optional["Hcp"] = Relationship(back_populates="interactions")


class Hcp(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    specialty: Optional[str] = None
    kols_level: Optional[int] = None
    decile_rank: Optional[int] = None
    
    interactions: List[Interaction] = Relationship(back_populates="hcp")

