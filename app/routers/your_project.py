from fastapi import APIRouter,HTTPException,Depends,status
from sqlalchemy.orm import Session
from app import database, models, oauth2
from app import schemas
from . import project,comment,sprint,task

router = APIRouter(prefix="/find_project", tags=["Project Details"])
@router.get("/")
def get_your_projects( db:Session=Depends(database.get_db),current_user=Depends(oauth2.get_current_user)):
    projects= db.query(models.Project).filter(models.Project.owner_id==current_user.id).all()
    if not projects:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"You don't have projects yet.")
    return projects

@router.get("/{project_id}")
def get_projects_info(
    project_id: int,
    db: Session = Depends(database.get_db),
    current_user = Depends(oauth2.get_current_user)
):
    '''try block implementation in this function is that if project/task etc didn't exists then database give nessage like project not found
,and for can't retrieve id from such comment and consequently error will riase so to handle such exception try block is used'''
    project = db.query(models.Project).filter(
        models.Project.owner_id == current_user.id,
        models.Project.id == project_id
    ).first()
    
    if not project:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"You don't have projects with id {project_id}."
            
        ) 
    
    all_sprints=[]
    all_tasks = []
    all_comments = []
    try:
        sprints = sprint.get_user_all_sprints(project_id, db=db, current_user=current_user)
        all_sprints.extend(sprints)
    except:
        pass
    for s in all_sprints:
        # tasks_instance = schemas.GetTask(project_id=project_id, sprint_id=s.id)# type:ignore
        try:
            sprint_tasks = task.get_all_tasks(project_id=project_id,sprint_id=s.id,db=db,current_user=current_user)
            all_tasks.extend(sprint_tasks)
        except HTTPException as err:
            # all_tasks.append(f"{err} for sprint with id {s.id}")
            pass
        for t in all_tasks:
            try:
                comments=comment.get_all_comment(project_id=project_id,sprint_id=s.id,task_id=t.id,db=db,current_user=current_user)
                all_comments.extend(comments)
            except Exception as err:
                # all_comments.append(f"{err}")
                pass
    return {"project": project, "sprints": all_sprints, "tasks": all_tasks,"comments":all_comments}
    