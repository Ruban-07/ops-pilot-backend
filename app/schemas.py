from pydantic import BaseModel
from datetime import datetime
from typing import Optional, List

class RunbookBase(BaseModel):
    title: str
    description: str
    steps: List[str]

class RunbookCreate(RunbookBase):
    pass

class Runbook(RunbookBase):
    id: int

    class Config:
        from_attributes = True

class IncidentBase(BaseModel):
    issue: str
    logs: Optional[str] = None
    metrics: Optional[str] = None

class IncidentCreate(IncidentBase):
    pass

class IncidentResponse(BaseModel):
    incident_id: int
    summary: str
    probable_causes: str
    next_actions: str
    runbook: Optional[Runbook] = None

    class Config:
        from_attributes = True

class IncidentListItem(BaseModel):
    id: int
    issue: str
    ai_summary: Optional[str]
    created_at: datetime

    class Config:
        from_attributes = True
