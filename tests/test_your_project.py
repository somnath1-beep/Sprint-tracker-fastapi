def test_your_project_info(test_project,test_sprint,test_task,test_comment,authorize_client):
    res = authorize_client.get("/find_project/1")
    assert res.status_code == 200
def test_if_not_proj(authorize_client):
    res = authorize_client.get("/find_project")
    assert res.status_code == 404
    res = authorize_client.get("/find_project/1")
    assert res.status_code == 404
def test_unauthorize_requests(test_project,test_sprint,test_task,test_comment,fake_user):
    res = fake_user.get("/find_project/1")
    assert res.status_code == 404
    assert res.json()["detail"] == "You don't have projects with id 1."
