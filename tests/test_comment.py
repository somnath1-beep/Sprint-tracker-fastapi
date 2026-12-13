def test_get_all_comment(test_project,test_sprint,test_task,test_comment,authorize_client):
    res = authorize_client.get("/comments/1/1/1")
    assert res.status_code == 200

def test_update_comment(test_project,test_sprint,test_task,test_comment,authorize_client):
    comment = {
    "content":" nice"
}
    res = authorize_client.put("/comments/1/1/1/1", json=comment)
    assert res.status_code == 200

def test_delete_comment(test_project,test_sprint,test_task,test_comment,authorize_client):
    res = authorize_client.delete("/comments/1/1/1/1")
    assert res.status_code == 200
def test_unauthorize_requests(test_project,test_sprint,test_task,test_comment,fake_user):
    comment = {
        "content":" nice"
    }
    res =fake_user.get("/comments/1/1/1")
    assert res.status_code == 403
    res = fake_user.put("/comments/1/1/1/1",json=comment)
    assert res.status_code == 403
    res = fake_user.delete("/comments/1/1/1/1")
    assert res.status_code == 403