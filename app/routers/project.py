from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from sqlalchemy.orm import Session
from ..database import get_db
from app import models, oauth2
from app import schemas

router = APIRouter(prefix ="/projects", tags=["projects"])

@router.post("/", response_model=schemas.ProjectResponse)
def create_project(project:schemas.CreateProject, db: Session = Depends(get_db), current_user = Depends(oauth2.get_current_user)):
    new_project = models.Project(name=project.name, key=project.key, description=project.description,owner_id=current_user.id)
    db.add(new_project)
    db.commit()
    db.refresh(new_project)
    return new_project

@router.get("/", response_model=List[schemas.ProjectResponse])
def get_all_user_projects(db: Session = Depends(get_db),current_user = Depends(oauth2.get_current_user)):
    projects = db.query(models.Project).filter(models.Project.owner_id == current_user.id).all()
    if not projects:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"No projects found for user {current_user.email}")
    return projects
@router.get("/{project_id}", response_model=schemas.ProjectResponse)
def get_project_by_id(project_id: int, db: Session = Depends(get_db), current_user = Depends(oauth2.get_current_user)):
    project = db.query(models.Project).filter(models.Project.id == project_id).first()
    if not project:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Project with id {project_id} not found")

    if project.owner_id!= current_user.id:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=f"Not authorized to perform requested action")
    return project

@router.delete("/{project_id}")
def delete_project(project_id: int, db: Session = Depends(get_db), current_user = Depends(oauth2.get_current_user)):
    project_query = db.query(models.Project).filter(models.Project.id == project_id)
    project = project_query.first()
    if not project:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Project with id {project_id} not found")
    if project.owner_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=f"Not authorized to perform requested action")
    project_query.delete(synchronize_session=False)
    db.commit()
    return {"message": "Project deleted successfully"}

@router.put("/{project_id}", response_model=schemas.ProjectResponse)
def update_project(project_id:int, project: schemas.CreateProject, db:Session = Depends(get_db), current_user = Depends(oauth2.get_current_user)):
    project_query = db.query(models.Project).filter(models.Project.id == project_id)
    existing_project = project_query.first()
    if not existing_project:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Project with id {project_id} not found")
    if existing_project.owner_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=f"Not authorized to perform requested action")
    project_query.update({"name": project.name, "key": project.key, "description": project.description})
    db.commit()
    db.refresh(existing_project)
    return existing_project