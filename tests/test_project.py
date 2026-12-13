def test_get_project_by_id(authorize_client, test_project):
    res = authorize_client.get(f"/projects/{test_project["id"]}")
    print(res.json())
    assert res.status_code == 200

def test_get_all_projects(test_project,authorize_client):
    res = authorize_client.get("/projects")
    print(res.json())
    assert res.status_code == 200

def test_del_projects(test_project,authorize_client):
    res=authorize_client.delete(f"/projects/{test_project["id"]}")
    assert res.status_code == 200

def test_update_project(authorize_client,test_project):
    project = {
    "name":"app dev",
    "key":"mad",
    "description":"mobile application"
}
    res = authorize_client.put("/projects/1",json=project)
    print(res.json())
    assert res.status_code == 200

def test_del_other_proj(test_project, fake_user):
    res=fake_user.delete(f"projects/{test_project["id"]}")
    assert res.status_code == 403

def test_unauthorize_requests(test_project, fake_user):
    project = {
        "name":"app dev",
        "key":"mad",
        "description":"mobile application"
    }
    res=fake_user.put(f"projects/1",json=project)
    assert res.status_code == 403
    res=fake_user.delete("/projects/1")
    assert res.status_code == 403

    