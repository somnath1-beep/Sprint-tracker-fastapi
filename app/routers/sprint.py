from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from sqlalchemy.orm import Session
from ..database import get_db
from app import models, oauth2
from app import schemas

router = APIRouter(prefix ="/sprints", tags=["sprints"])

@router.post("/{project_id}", response_model=schemas.SprintResponse)
def create_sprint(project_id:int,sprint:schemas.CreateSprint, db: Session = Depends(get_db), current_user = Depends(oauth2.get_current_user)):
    project = db.query(models.Project).filter(models.Project.id == project_id).first()
    if not project:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Project with id {project_id} not found")
    if project.owner_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=f"Not authorized to create sprint for this project")
    new_sprint = models.Sprint(name=sprint.name, start_date=sprint.start_date, end_date=sprint.end_date, project_id=project_id)
    db.add(new_sprint)
    db.commit()
    db.refresh(new_sprint)
    return new_sprint

@router.get("/{project_id}", response_model=List[schemas.SprintResponse])
def get_user_all_sprints(project_id:int, db: Session = Depends(get_db), current_user = Depends(oauth2.get_current_user)):
    project = db.query(models.Project).filter(models.Project.id == project_id).first()
    if not project:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Project with id {project_id} not found")
    if project.owner_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=f"Not authorized to view sprints for this project")
    sprints = db.query(models.Sprint).filter(models.Sprint.project_id == project_id).all()
    if not sprints:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"sprints are not created yet")
    return sprints

@router.get("/{project_id}/{sprint_id}", response_model=schemas.SprintResponse)
def get_user_single_sprint(project_id:int, sprint_id:int, db: Session = Depends(get_db), current_user = Depends(oauth2.get_current_user)):
    project = db.query(models.Project).filter(models.Project.id == project_id).first()
    if not project:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Project with id {project_id} not found")
    if project.owner_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=f"Not authorized to view this sprint")
    sprint = db.query(models.Sprint).filter(models.Sprint.id == sprint_id, models.Sprint.project_id == project_id).first()
    if not sprint:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Sprint with id {sprint_id} not found")
    return sprint   
@router.put("/{project_id}/{sprint_id}", response_model=schemas.SprintResponse)
def update_sprint( project_id:int,sprint_id:int,sprint:schemas.CreateSprint, db: Session = Depends(get_db), current_user = Depends(oauth2.get_current_user)):
    project = db.query(models.Project).filter(models.Project.id ==project_id).first()
    if not project:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Project with id {project_id} not found")
    if project.owner_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=f"Not authorized to update this sprint")
    sprint_query = db.query(models.Sprint).filter(models.Sprint.id ==sprint_id, models.Sprint.project_id ==project_id)
    existing_sprint = sprint_query.first()
    if not existing_sprint:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Sprint with id {sprint_id} not found")
    sprint_query.update({"name": sprint.name, "start_date": sprint.start_date, "end_date": sprint.end_date})
    db.commit()
    db.refresh(existing_sprint)
    return existing_sprint

@router.delete("/{project_id}/{sprint_id}")
def delete_sprint(project_id:int, sprint_id:int, db: Session = Depends(get_db), current_user = Depends(oauth2.get_current_user)):
    project = db.query(models.Project).filter(models.Project.id == project_id).first()
    if not project:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Project with id {project_id} not found")
    if project.owner_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=f"Not authorized to delete this sprint")
    sprint_query = db.query(models.Sprint).filter(models.Sprint.id == sprint_id, models.Sprint.project_id == project_id)
    existing_sprint = sprint_query.first()
    if not existing_sprint:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Sprint with id {sprint_id} not found")
    sprint_query.delete(synchronize_session=False)
    db.commit()
    return {"message": "Sprint deleted successfully"}