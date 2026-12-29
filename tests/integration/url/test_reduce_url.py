import pytest

@pytest.mark.asyncio 
async def test_reduce_url_success(test_client):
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

    # send request

    test_url = {
        "url": "http://testurl.com"
    }
    url_shortner_response = await test_client.post(
        "/api/v1/url-shortener",
        json = test_url
    )

    assert url_shortner_response.status_code == 201