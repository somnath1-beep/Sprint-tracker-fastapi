
def test_create_sprint(test_project,authorize_client):
    sprint = {
    "name": "sprint 1",
    "start_date": "12-8-2026",
    "end_date": "12-12-2026"
}
    res = authorize_client.post("/sprints/1",json=sprint)
    assert res.status_code == 200

def test_get_all_sprints(test_project,authorize_client,test_sprint):
    res = authorize_client.get("/sprints/1")
    assert res.status_code == 200
def test_update_sprint(test_project,test_sprint,authorize_client):
    sprints={
    "name": "sprint 1",
    "start_date": "12-8-2026",
    "end_date": "12-12-2026"

}    
    
    res = authorize_client.put("/sprints/1/1",json=sprints)
    assert res.status_code == 200

def test_delete_sprint(test_project,test_sprint,authorize_client):
    res = authorize_client.delete("/sprints/1/1")
    assert res.status_code == 200
def test_unauthorize_requests(test_project,test_sprint,fake_user):
    res = fake_user.delete("/sprints/1/1")
    assert res.status_code == 403
    sprints={
        "name": "sprint 1",
        "start_date": "12-8-2026",
        "end_date": "12-12-2026"
    
    }    
        
    res = fake_user.put("/sprints/1/1",json=sprints)
    assert res.status_code == 403
    res = fake_user.get("/sprints/1")
    assert res.status_code == 403