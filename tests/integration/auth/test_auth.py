import pytest


@pytest.mark.asyncio
async def test_signup_route(test_client):
    test_payload = {
        "name": "test_name",
        "email": "test@testtest.com",
        "password": "shekhar29"
    }

    response = await test_client.post(
        "/api/v1/signup",
        json = test_payload
    )

    assert response.status_code == 201

@pytest.mark.asyncio
async def test_login_route_success(test_client):
    test_payload = {
            "name": "test_name",
            "email": "test@testtest.com",
            "password": "shekhar29"
        }
    
    response = await test_client.post(
        "/api/v1/signup",
        json = test_payload
    )
    
    response = await test_client.post(
        "/api/v1/login",
        data={
            "username": "test@testtest.com", 
            "password": "shekhar29"
        }
    )

    assert response.status_code == 200

@pytest.mark.asyncio
async def test_login_route_user_not_found(test_client):

    response = await test_client.post(
        "/api/v1/login",
        data={
            "username": "test@test.com",
            "password": "shekhar29"
        }
    )

    assert response.status_code == 401

@pytest.mark.asyncio
async def test_login_route_invalid_credentials(test_client):
    test_payload = {
            "name": "test_name",
            "email": "test@testtest.com",
            "password": "shekhar29"
        }
    
    signup_response = await test_client.post(
        "/api/v1/signup",
        json = test_payload
    )

    assert signup_response.status_code == 201
    login_response = await test_client.post(
        "/api/v1/login",
        data={
            "username": "wrongemail@test.com",
            "password": "wrongpassword"
        }
    )

    assert login_response.status_code == 401


