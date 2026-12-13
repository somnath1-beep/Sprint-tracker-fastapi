from fastapi import APIRouter, HTTPException,status, Depends
from sqlalchemy.orm import Session
from app import models, schemas, database, oauth2

router = APIRouter(prefix="/comments/{project_id}/{sprint_id}/{task_id}", tags=["Comments"])

@router.post("/")
def create_comment(project_id:int, sprint_id:int, task_id:int,comment:schemas.CreateComment,db:Session=Depends(database.get_db),current_user=Depends(oauth2.get_current_user)):
    project = db.query(models.Project).filter(models.Project.id ==project_id).first()
    if not project:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"Project with id {project_id} not found")
    sprint = db.query(models.Sprint).filter(models.Sprint.id == sprint_id).first()
    if project.owner_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=f"Not authorized to create comment for this project")
    if not sprint:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"Sprint with id {sprint_id} not found")
    task = db.query(models.Task).filter(models.Task.id ==task_id).first()
    if not task:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"Task with id {task_id} not found")
    new_comment=models.Comment(content=comment.content,project_id=project_id,sprint_id=sprint_id,task_id=task_id)
    db.add(new_comment)
    db.commit()
    db.refresh(new_comment)
    return new_comment
@router.get("/")
def get_all_comment(project_id:int, sprint_id:int, task_id:int,db:Session=Depends(database.get_db), current_user=Depends(oauth2.get_current_user)):
    project = db.query(models.Project).filter(models.Project.id ==project_id).first()
    if not project:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Project with id {project_id} not found")
    if project.owner_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=f"Not authorized to view comment for this project")
    comment_query=db.query(models.Comment).filter(models.Comment.project_id==project_id, models.Comment.task_id==task_id, 
                                                  models.Comment.sprint_id==sprint_id).all()
    if not comment_query:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Comment not found")
    return comment_query

@router.put("/{comment_id}")
def update_comment(project_id:int, sprint_id:int, task_id:int,comment_id:int,comment:schemas.CreateComment,db:Session=Depends(database.get_db), current_user=Depends(oauth2.get_current_user)):
    project = db.query(models.Project).filter(models.Project.id ==project_id).first()
    if not project:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Project with id {project_id} not found")
    if project.owner_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=f"Not authorized to update the comment")
    comment_query=db.query(models.Comment).filter(models.Comment.project_id==project_id, models.Comment.task_id==task_id, 
                                                  models.Comment.sprint_id==sprint_id,
                                                  models.Comment.id==comment_id)
    comments=comment_query.first()
    if not comments:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Comments not found to be updated")
    comment_query.update({"content":comment.content,"project_id":project_id,"sprint_id":sprint_id,
                          "task_id":task_id})
    db.commit()
    db.refresh(comments)
    return comments
@router.delete("/{comment_id}")
def delete_comment(project_id:int, sprint_id:int, task_id:int,comment_id:int,db:Session=Depends(database.get_db), current_user=Depends(oauth2.get_current_user)):
    project = db.query(models.Project).filter(models.Project.id ==project_id).first()
    if not project:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Project with id {project_id} not found")
    if project.owner_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=f"Not authorized to delete the comment")
    comment_query=db.query(models.Comment).filter(models.Comment.project_id==project_id, models.Comment.task_id==task_id, models.Comment.sprint_id==sprint_id,
                                                    models.Comment.id==comment_id)
    comments=comment_query.first()
    if not comments:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Comments not found to be deleted")
    comment_query.delete(synchronize_session=False)
    db.commit()
    return {"message": "Comment deleted successfully"}