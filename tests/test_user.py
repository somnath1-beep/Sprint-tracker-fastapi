def test_create_users(client):
    user={"email":"somnath@gmail.com",
          "password":"somnath123"}
    res=client.post("/users",json=user)
    new_user=res.json()
    print(new_user)
    assert res.status_code == 200
    assert new_user["email"]==user["email"]

def test_get_all_user(authorize_client):
    res = authorize_client.get("/users")
    assert res.status_code == 200
    assert res.json()[0]["email"]=="somnath@gmail.com"

