from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from app.database import get_db, Base
from app.config import settings
import pytest
from app.main import app
from sqlalchemy.orm import sessionmaker
from app import models

url = f"postgresql+psycopg2://{settings.database_username}:{settings.database_password}@{settings.database_hostname}/sprint_tracker_testing_db"
engine = create_engine(url=url)
TestingSession_local = sessionmaker(bind=engine, autoflush=False,autocommit=False)
Base.metadata.create_all(bind=engine)
@pytest.fixture(scope="function")
def session():
    ''' crate a new database session for a test and after the test is completed drop all the tables
      and create new tables for next test'''
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    db = TestingSession_local()
    try:
        yield db
    finally:
        db.close()

@pytest.fixture(scope="function")
def client(session):
    ''' this fixture will create a new database session for each test and override the get_db dependency to use this session.
    This way, each test will have its own isolated database session and will not interfere with other tests.'''
    def override_get_db():
        db=TestingSession_local()
        try:
            yield db
        finally:
            db.close()
    
    app.dependency_overrides[get_db] = override_get_db
    yield TestClient(app)

@pytest.fixture()
def test_user(client,session):
    user=session.query(models.User).filter(models.User.email=="somnath@gmail.com").first()
    if not user:
        new_user = {"email":"somnath@gmail.com","password":"somnath123"}
        res=client.post("/users", json=new_user)
        return res.json()
    # assert res.json()["email"]=="somnath@gmail.com"
    # assert res.json()["password"]=="somnath123"
    # assert res.status_code == 201
    return user

@pytest.fixture(scope="function")
def authorize_client(client,test_user):
    response = client.post("/login", data={"username": test_user["email"], "password":"somnath123"})
    token = response.json()["access_token"]
    client.headers.update({"Authorization": f"Bearer {token}"})
    return client
@pytest.fixture()
def test_project(authorize_client):
    project={
    "name":"mobile app dev",
    "key":"mad",
    "description":"mobile application"
            }
    proj_res = authorize_client.post("/projects",json=project)
    demo_proj = proj_res.json()
    return demo_proj
@pytest.fixture()
def test_sprint(authorize_client):
    sprints = {
    "name": "sprint 1",
    "start_date": "12-8-2026",
    "end_date": "12-12-2026"
            }
    res = authorize_client.post("/sprints/1",json=sprints)
    return res.json()
@pytest.fixture()
def test_task(authorize_client):
    tasks = {
    "title":"dashboard",
    "description":"bikram"
}
    res = authorize_client.post("/tasks/1/1",json=tasks)
    return res.json()

@pytest.fixture()
def test_comment(authorize_client):
    comments = {
    "content":" very nice"
}
    res = authorize_client.post("/comments/1/1/1",json=comments)
    return res.json()

@pytest.fixture()
def fake_user(client):
    new_user = {"email":"bikram@gmail.com","password":"somnath123"}
    res=client.post("/users", json=new_user)
    response = client.post("/login", data={"username": new_user["email"], "password":new_user["password"]})
    token = response.json()["access_token"]
    client.headers.update({"Authorization": f"Bearer {token}"})
    return client
    



    
    
