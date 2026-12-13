from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app import models
from. import database
from app.routers import project, user, auth, sprint, task, comment, your_project
app = FastAPI()
#models.Base.metadata.create_all(bind=database.engine)
origins = ["*"]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
@app.get("/")

def say_hi():
    return {"message":"Hi, Welcome to Sprint Tracker API"}
app.include_router(user.router)
app.include_router(project.router)
app.include_router(auth.router)
app.include_router(sprint.router)
app.include_router(task.router)
app.include_router(comment.router)
app.include_router(your_project.router)