import requests
import os
from dotenv import load_dotenv
from core.settings.environments import Environment
from core.clients.endpoints import Endpoints
from core.settings.config import Users, Timeout
from requests.auth import HTTPBasicAuth
import allure

load_dotenv()

class ApiClient:
    def __init__(self, token=None):
        environment_str = os.getenv("ENVIRONMENT")
        try:
            environment = Environment[environment_str]
        except KeyError:
            raise ValueError(f"Unsupported environment: {environment_str}")

        self.base_url = self.get_base_url(environment)
        self.session = requests.Session()
        self.session.headers = {
            "Accept": "application/json"
        }

    def get_base_url(self, environment: Environment) -> str:
        if environment == Environment.TEST:
            return os.getenv("TEST_BASE_URL")
        elif environment == Environment.PROD:
            return os.getenv("PROD_BASE_URL")
        else:
            raise ValueError(f"Unsupported environment: {environment}")

    def get(self, endpoint, params=None, status_code=200):
        url = f"{self.base_url}{endpoint}"
        response = requests.get(url, headers=self.headers, params=params)
        if status_code:
            assert response.status_code == status_code
        return response.json()

    def post(self, endpoint, data=None, status_code=200):
        url = f"{self.base_url}{endpoint}"
        response = requests.post(url, headers=self.headers, json=data)
        if status_code:
            assert response.status_code == status_code
        return response.json()

    def ping(self):
        with allure.step("Ping api client"):
            url = f"{self.base_url}{Endpoints.PING_ENDPOINT.value}"
            response = self.session.get(url)
            response.raise_for_status()
        with allure.step("Check status code"):
            assert response.status_code == 201, f"Unexpected status code {response.status_code}"
        return response.status_code

    def auth(self):
        with allure.step("Auth"):
            url = f"{self.base_url}{Endpoints.AUTH_ENDPOINT.value}"
            payload = {"username" : Users.USERNAME.value, "password" : Users.PASSWORD.value}
            response = self.session.post(url, json=payload, timeout=Timeout.TIMEOUT.value)
            response.raise_for_status()
        with allure.step("Check status code"):
            assert response.status_code == 200, f"Unexpected status code {response.status_code}"
        token = response.json().get("token")
        with allure.step("Update header with token"):
            self.session.headers.update({"Authorization": f"Bearer {token}"})
        return token

    def get_booking_by_id(self, booking_id):
        with allure.step("Get booking by id"):
            url = f"{self.base_url}{Endpoints.BOOKING_ENDPOINT.value}/{booking_id}"
            response = self.session.get(url)
            response.raise_for_status()
        with allure.step("Check status code"):
            assert response.status_code == 200, f"Unexpected status code {response.status_code}"
        return response.json()

    def detele_booking_by_id(self, booking_id):
        with allure.step("Delete booking by id"):
            url = f"{self.base_url}{Endpoints.BOOKING_ENDPOINT.value}/{booking_id}"
            response = self.session.delete(url, auth=HTTPBasicAuth(Users.USERNAME.value, Users.PASSWORD.value))
            response.raise_for_status()
        with allure.step("Check status code"):
            assert response.status_code == 201, f"Unexpected status code {response.status_code}"
        return response.status_code

    def create_booking(self, booking_data):
        with allure.step("Create booking"):
            url = f"{self.base_url}{Endpoints.BOOKING_ENDPOINT.value}"
            response = self.session.post(url, json=booking_data)
        with allure.step("Check status code"):
            assert response.status_code == 200, f"Unexpected status code {response.status_code}"
        return response.json()

    def get_booking_ids(self, params=None):
        with allure.step("Get booking ids"):
            url = f"{self.base_url}{Endpoints.BOOKING_ENDPOINT.value}"
            response = self.session.get(url, params=params)
            response.raise_for_status()
        with allure.step("Check status code"):
            assert response.status_code == 200, f"Unexpected status code {response.status_code}"
        return response.json()

    def update_booking_by_id(self, booking_id, booking_data):
        with allure.step("Update booking by id"):
            url = f"{self.base_url}{Endpoints.BOOKING_ENDPOINT.value}/{booking_id}"
            response = self.session.put(url, auth=HTTPBasicAuth(Users.USERNAME.value, Users.PASSWORD.value), json=booking_data)
            response.raise_for_status()
        with allure.step("Check status code"):
            assert response.status_code == 200, f"Unexpected status code {response.status_code}"
        return response.json()

    def partial_update_booking_by_id(self, booking_id, booking_data):
        with allure.step("Partial update booking by id"):
            url = f"{self.base_url}{Endpoints.BOOKING_ENDPOINT.value}/{booking_id}"
            response = self.session.patch(url, auth=HTTPBasicAuth(Users.USERNAME.value, Users.PASSWORD.value), json=booking_data)
            response.raise_for_status()
        with allure.step("Check status code"):
            assert response.status_code == 200, f"Unexpected status code {response.status_code}"
        return response.json()