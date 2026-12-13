from sqlalchemy import ForeignKey, String, Integer, Column, DateTime, func
from .database import Base
from sqlalchemy.orm import relationship
class User(Base):
    __tablename__ = "users"
    id=Column(Integer, primary_key=True,index=True)
    email=Column(String, unique=True, nullable=False)
    password=Column(String, nullable=False)
    role=Column(String, default="user")
    is_active=Column(Integer, default=1)
    created_at=Column(DateTime(timezone=True), default=func.now())
class Project(Base):
    __tablename__ = "projects"
    id=Column(Integer, primary_key=True,index=True)
    name=Column(String,nullable=False)
    key=Column(String,nullable=False)
    description=Column(String,nullable=True)
    owner_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    created_at=Column(DateTime(timezone=True), default=func.now())
    owner = relationship("User", backref="projects")

class Sprint(Base):
    __tablename__ = "sprints"
    id=Column(Integer, primary_key=True,index=True)
    name=Column(String,nullable=False)
    start_date=Column(DateTime(timezone=True),nullable=False)
    end_date=Column(DateTime(timezone=True),nullable=False)
    project_id=Column(Integer,ForeignKey("projects.id",ondelete="CASCADE"),nullable=False)
    status=Column(String,default="active")
    created_at=Column(DateTime(timezone=True), default=func.now())
    project = relationship("Project", backref="sprints")

class Task(Base):
    __tablename__ = "tasks"
    id=Column(Integer, primary_key=True,index=True)
    title=Column(String,nullable=False)
    description=Column(String,nullable=True)
    status=Column(String,default="todo")
    priority=Column(String,default="medium")
    sprint_id=Column(Integer,ForeignKey("sprints.id",ondelete="CASCADE"),nullable=False)
    project_id=Column(Integer,ForeignKey("projects.id",ondelete="CASCADE"),nullable=False)
    created_at=Column(DateTime(timezone=True), default=func.now())

class Comment(Base):
    __tablename__ = "comments"
    id=Column(Integer, primary_key=True,index=True)
    content=Column(String,nullable=False)
    task_id=Column(Integer,ForeignKey("tasks.id",ondelete="CASCADE"),nullable=False)
    project_id=Column(Integer,ForeignKey("projects.id",ondelete="CASCADE"),nullable=False)
    sprint_id=Column(Integer,ForeignKey("sprints.id",ondelete="CASCADE"),nullable=False)
    created_at=Column(DateTime(timezone=True), default=func.now())
