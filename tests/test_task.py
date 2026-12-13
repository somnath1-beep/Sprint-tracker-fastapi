def test_create_task(test_project,test_sprint,authorize_client,):
    tasks = {
    "title":"dashboard",
    "description":"bikram"
            }
    res = authorize_client.post("/tasks/1/1",json=tasks)
    assert res.status_code == 200

def test_get_all_tasks(test_project,test_sprint,test_task,authorize_client,):
    res = authorize_client.get("/tasks/1/1")
    assert res.status_code == 200
def test_update_task(test_project,test_sprint,  test_task,authorize_client,):
    tasks={
    "title":"create dashboard",
    "description":"bikram"
}  
    
    res = authorize_client.put("/tasks/1/1/1",json=tasks)
    assert res.status_code == 200

def test_delete_task(test_project,test_sprint, test_task,authorize_client):
    res = authorize_client.delete("/tasks/1/1/1")
    assert res.status_code == 200
def test_unauthorize_requests(test_project,test_sprint,test_task,fake_user):
    
    res = fake_user.delete("/tasks/1/1/1")
    assert res.status_code == 403
    tasks={
        "title":"create dashboard",
        "description":"bikram"
    }  
        
    res = fake_user.put("/tasks/1/1/1",json=tasks)
    assert res.status_code == 403
    res = fake_user.get("/tasks/1/1")
    assert res.status_code == 403