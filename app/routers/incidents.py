from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from ..database import get_db
from .. import models, schemas
from ..services.ai_service import AIService
from ..services.rag_service import rag_service

router = APIRouter()

@router.post("/incidents", response_model=schemas.IncidentResponse)
def create_incident(incident: schemas.IncidentCreate, db: Session = Depends(get_db)):
    # 1. Run AI Triage
    triage_results = AIService.triage_incident(
        issue=incident.issue,
        logs=incident.logs,
        metrics=incident.metrics
    )
    
    # 2. RAG Search for relevant runbook
    # We search based on the issue description and AI summary
    search_query = f"{incident.issue} {triage_results.get('summary', '')}"
    suggested_runbook_id = rag_service.search_runbook(search_query)
    
    # 3. Store incident in PostgreSQL
    db_incident = models.Incident(
        issue=incident.issue,
        logs=incident.logs,
        metrics=incident.metrics,
        ai_summary=triage_results.get("summary"),
        probable_causes=triage_results.get("probable_causes"),
        next_actions=triage_results.get("next_actions"),
        runbook_id=suggested_runbook_id
    )
    db.add(db_incident)
    db.commit()
    db.refresh(db_incident)
    
    # Get runbook details if found
    runbook_data = None
    if suggested_runbook_id:
        runbook = db.query(models.Runbook).filter(models.Runbook.id == suggested_runbook_id).first()
        if runbook:
            runbook_data = schemas.Runbook.model_validate(runbook)

    return {
        "incident_id": db_incident.id,
        "summary": db_incident.ai_summary,
        "probable_causes": db_incident.probable_causes,
        "next_actions": db_incident.next_actions,
        "runbook": runbook_data
    }

@router.get("/incidents", response_model=List[schemas.IncidentListItem])
def list_incidents(db: Session = Depends(get_db)):
    return db.query(models.Incident).all()

@router.get("/runbooks", response_model=List[schemas.Runbook])
def list_runbooks(db: Session = Depends(get_db)):
    return db.query(models.Runbook).all()
