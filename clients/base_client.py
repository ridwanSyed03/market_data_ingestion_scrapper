import requests

class BaseAPIClient:
    """
    Base class for all HTTP clients
    """

    def __init__(self, base_url: str, access_token: str, timeout: int = 30):
        if not base_url:
            raise ValueError("base_url is required")
        if not access_token:
            raise ValueError("access_token is required")

        self.base_url = base_url
        self.timeout = timeout
        self.headers = {
            "Content-Type": "application/json",
            "accessToken": access_token
        }

    def post(self, payload: dict):
        response = requests.post(
            self.base_url,
            headers=self.headers,
            json=payload,
            timeout=self.timeout
        )
        response.raise_for_status()
        return response.json()
