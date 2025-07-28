import os
import requests
from dotenv import load_dotenv
import logging


load_dotenv(dotenv_path=os.path.join(os.path.dirname(os.path.dirname(__file__)), 'config', '.env'))

class APIClient:
    def __init__(self):
        self.base_url = os.getenv("API_BASE_URL", "https://jsonplaceholder.typicode.com")
        self.headers = {"Content-Type": "application/json"}

    def get(self, endpoint, params=None):
        url = f"{self.base_url}{endpoint}"
        try:
            response = requests.get(url, params=params, headers=self.headers)
            # Don't raise exceptions for status codes - let tests handle them
            return response
        except requests.exceptions.RequestException as e:
            raise # Re-raise the exception to propagate failure

    def post(self, endpoint, payload):
        url = f"{self.base_url}{endpoint}"
        try:
            response = requests.post(url, json=payload, headers=self.headers)
            # Don't raise exceptions for status codes - let tests handle them
            return response
        except requests.exceptions.RequestException as e:
            raise

    def put(self, endpoint, payload):
        url = f"{self.base_url}{endpoint}"
        try:
            response = requests.put(url, json=payload, headers=self.headers)
            response.raise_for_status()
            return response
        except requests.exceptions.RequestException as e:
            raise

    def delete(self, endpoint, payload=None):
        url = f"{self.base_url}{endpoint}"
        try:
            response = requests.delete(url, json=payload, headers=self.headers)
            response.raise_for_status()
            return response
        except requests.exceptions.RequestException as e:
            raise