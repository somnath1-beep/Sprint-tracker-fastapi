from fastapi import APIRouter, HTTPException,status, Depends
from sqlalchemy.orm import Session
from app import models, schemas, database, oauth2

router = APIRouter(prefix="/tasks", tags=["Task"])

@router.post("/{project_id}/{sprint_id}", response_model = schemas.TaskResponse)
def create_task(project_id:int,sprint_id:int,task:schemas.CreateTask, db:Session=Depends(database.get_db), current_user=Depends(oauth2.get_current_user)):
    project=db.query(models.Project).filter(models.Project.id==project_id).first()
    if not project:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f'Project with id {project_id} not found ')
    if project.owner_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=f"Not authorized to create task for this project")
    sprints=db.query(models.Sprint).filter(models.Sprint.id==sprint_id, models.Sprint.project_id==project_id).first()
    if not sprints:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f'Sprint with id {sprint_id} not found ')
    new_task = models.Task(title=task.title, description=task.description, sprint_id=sprint_id, project_id=project_id)
    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    return new_task

@router.get("/{project_id}/{sprint_id}", response_model = list[schemas.TaskResponse])
def get_all_tasks(project_id:int,sprint_id:int,db:Session=Depends(database.get_db), current_user=Depends(oauth2.get_current_user)):
    project=db.query(models.Project).filter(models.Project.id==project_id).first()
    if not project:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f'Project with id {project_id} not found ')
    if project.owner_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=f"Not authorized to view task for this project")
    sprints=db.query(models.Sprint).filter(models.Sprint.id==sprint_id, models.Sprint.project_id==project_id).first()
    if not sprints:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f'Sprint with id {sprint_id} not found ')
    task_query = db.query(models.Task).filter(models.Task.sprint_id==sprint_id, models.Task.project_id==project_id).all()
    if not task_query:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"Task not found")
    return task_query
@router.get("/{project_id}/{sprint_id}/{task_id}", response_model = schemas.TaskResponse)
def get_task_by_id(project_id:int, sprint_id:int, task_id:int, db:Session=Depends(database.get_db), current_user=Depends(oauth2.get_current_user)):
    project=db.query(models.Project).filter(models.Project.id==project_id).first()
    if not project:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f'Project with id {project_id} not found ')
    if project.owner_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=f"Not authorized to view task for this project")
    sprints=db.query(models.Sprint).filter(models.Sprint.id==sprint_id, models.Sprint.project_id==project_id).first()
    if not sprints:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f'Sprint with id {sprint_id} not found ')
    task_query = db.query(models.Task).filter(models.Task.sprint_id==sprint_id, models.Task.project_id==project_id,models.Task.id == task_id).first()
    if not task_query:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"Task with id {task_id} not found")
    return task_query

@router.put("/{project_id}/{sprint_id}/{task_id}", response_model = schemas.TaskResponse)
def update_task(project_id:int, sprint_id:int, task_id:int,task:schemas.CreateTask, db:Session=Depends(database.get_db), current_user=Depends(oauth2.get_current_user)):
    project=db.query(models.Project).filter(models.Project.id==project_id).first()
    if not project:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f'Project with id {project_id} not found ')
    if project.owner_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=f"Not authorized to update task for this project")
    sprints=db.query(models.Sprint).filter(models.Sprint.id==sprint_id, models.Sprint.project_id==project_id).first()
    if not sprints:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f'Sprint with id {sprint_id} not found ')
    task_query = db.query(models.Task).filter(models.Task.id==task_id, models.Task.sprint_id==sprint_id,models.Task.project_id==project_id)
    existing_task = task_query.first()
    if not existing_task:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f'Task with id {task_id} not found ')
    task_query.update({"title": task.title, "description": task.description})
    db.commit()
    db.refresh(existing_task)
    return existing_task

@router.delete("/{project_id}/{sprint_id}/{task_id}")
def delete_task(project_id:int, sprint_id:int, task_id:int,db:Session=Depends(database.get_db), current_user=Depends(oauth2.get_current_user)):
    project=db.query(models.Project).filter(models.Project.id==project_id).first()
    if not project:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f'Project with id {project_id} not found ')
    if project.owner_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=f"Not authorized to delete task for this project")
    sprints=db.query(models.Sprint).filter(models.Sprint.id==sprint_id, models.Sprint.project_id==project_id).first()
    if not sprints:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f'Sprint with id {sprint_id} not found ')
    task_query = db.query(models.Task).filter(models.Task.id==task_id, models.Task.sprint_id==sprint_id,models.Task.project_id==project_id)
    existing_task = task_query.first()
    if not existing_task:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f'Task with id {task_id} not found ')
    task_query.delete(synchronize_session=False)
    db.commit()
    return {"message": "Task deleted successfully"}