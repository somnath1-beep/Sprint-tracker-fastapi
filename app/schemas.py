from pydantic import BaseModel, EmailStr, ConfigDict
from datetime import datetime

class CreateUser(BaseModel):
    email: EmailStr
    password: str

class UserResponse(BaseModel):
    id: int
    email: EmailStr
    role: str
    is_active: int
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)

class CreateProject(BaseModel):
    name: str
    key: str
    description: str | None = None
    model_config = ConfigDict(from_attributes=True)

class ProjectResponse(BaseModel):
    id: int
    name: str
    key: str
    description: str | None = None
    created_at: datetime
    owner_id: int
    owner: UserResponse
    model_config = ConfigDict(from_attributes=True)

class CreateSprint(BaseModel):
    name: str
    start_date: str
    end_date: str
    #project_id: int

class SprintResponse(BaseModel):
    id: int
    name: str
    start_date: datetime
    end_date: datetime
    status: str
    created_at: datetime
    #project_id: int
    project: ProjectResponse
    model_config = ConfigDict(from_attributes=True)

class CreateTask(BaseModel):
    title:str
    description:str
    status:str | None = "todo"
    priority:str | None = "medium"
class GetTask(BaseModel):
    project_id:int
    sprint_id:int
    task_id:int | None = None

class TaskResponse(BaseModel):
    id:int
    title:str
    description:str | None = None
    status:str
    priority:str
    created_at:datetime
    sprint_id:int
    model_config = ConfigDict(from_attributes=True)

class CreateComment(BaseModel):
    content:str
    # task_id:int
    # project_id:int
    # sprint_id:int
class CommentResponse(BaseModel):
    id:int
    content:str
    task_id:int
    project_id:int
    created_at:datetime
    model_config = ConfigDict(from_attributes=True)