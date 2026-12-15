from locust import HttpUser, task, between
import random

class URLShortenerUser(HttpUser):
    wait_time = between(1, 3)

    def on_start(self):
        ...

        response = self.client.post(
            '/v1/signin',
            json={
                "name": "test",
                "email": "test@test.com",
                "password": "test123"
            },
            )