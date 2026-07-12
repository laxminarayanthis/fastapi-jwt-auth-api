import random
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_login_success():
    login_data = {
        "username": "rohan_kumar",
        "password": "Hello@12"
    }
    
    response = client.post("/api/v1/auth/login", data=login_data)
    
    assert response.status_code == 200
    
    response_json = response.json()
    assert "access_token" in response_json
    assert response_json['token_type'] == 'bearer'
    

def test_login_wrong_password():
    login_data = {
        "username": "rohan_kumar",
        "password": "Hello@123"
    }
    
    response = client.post("/api/v1/auth/login", data=login_data)

    assert response.status_code == 401
    assert response.json()["detail"] == "Incorrect username/email or password"
    
    
    
def test_register_user_success():
    random_id = random.randint(1000, 9999)
    registration_payload = {
        "email": f"new_user_{random_id}@yopmail.com",
        "username": f"new_user_{random_id}",
        "password": "Hello@12",
        "full_name": f"New User {random_id}"
    }
    
    response = client.post("/api/v1/auth/register", json=registration_payload)
    
    assert response.status_code == 201
    
    response_data = response.json()
    assert response_data['email'] == registration_payload["email"]
    assert response_data['username'] == registration_payload['username']
    assert "id" in response_data
    assert "hashed_password" not in response_data 