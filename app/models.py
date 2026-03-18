from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, JSON
from sqlalchemy.orm import relationship
from datetime import datetime
from .database import Base

class Runbook(Base):
    __tablename__ = "runbooks"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    description = Column(Text)
    steps = Column(JSON)  # Stored as a list of strings

    incidents = relationship("Incident", back_populates="runbook")

class Incident(Base):
    __tablename__ = "incidents"

    id = Column(Integer, primary_key=True, index=True)
    issue = Column(String, nullable=False)
    logs = Column(Text, nullable=True)
    metrics = Column(Text, nullable=True)
    
    # AI Triage results
    ai_summary = Column(Text, nullable=True)
    probable_causes = Column(Text, nullable=True)
    next_actions = Column(Text, nullable=True)
    
    runbook_id = Column(Integer, ForeignKey("runbooks.id"), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    runbook = relationship("Runbook", back_populates="incidents")
