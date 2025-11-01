import allure
import pytest
import requests
import jsonschema
from dotenv import load_dotenv
from pydantic import ValidationError

from core.models.booking import BookingResponce
from tests.schemas.booking_schema import BOOKING_SCHEMA
from conftest import generate_random_booking_data, api_client, generate_empty_booking_data, generate_random_booking_data_without_total_price

from core.clients.api_client import ApiClient
import os


load_dotenv()

@allure.feature("Test Booking")
@allure.title("Test create booking")
def test_create_booking(generate_random_booking_data, api_client):
    with allure.step("Preparing data to create booking"):
        payload = generate_random_booking_data
        responce = api_client.create_booking(payload)

    with allure.step("Validating by JSON schema"):
        jsonschema.validate(instance=responce, schema=BOOKING_SCHEMA)

    with allure.step("Validation by Pydantic"):
        try:
            BookingResponce(**responce)
        except ValidationError as e:
            raise ValidationError(f'Response validation error: {e}')

    with allure.step("Assert JSON response"):
        assert 'bookingid' in responce, "Booking ID not found in response"
        assert payload['firstname'] == responce['booking']['firstname'], "First name isn't equal to expected value"
        assert payload['lastname'] == responce['booking']['lastname'], "Last name isn't equal to expected value"
        assert payload['totalprice'] == responce['booking']['totalprice'], "Total price isn't equal to expected value"
        assert payload['depositpaid'] == responce['booking']['depositpaid'], "Deposit paid isn't equal to expected value"
        assert payload['bookingdates']['checkout'] == responce['booking']['bookingdates']['checkout'], "Checkout date isn't equal to expected value"
        assert payload['bookingdates']['checkin'] == responce['booking']['bookingdates']['checkin'], "Checkin date isn't equal to expected value"
        assert payload['additionalneeds'] == responce['booking']['additionalneeds'], "Booking dates isn't equal to expected value"

@allure.feature("Test Booking")
@allure.title("Test create booking with empty data")
def test_create_booking_with_empty_body(generate_empty_booking_data, api_client):
    with allure.step("Assert response status code with empty body in request"):
        payload = generate_empty_booking_data
        with pytest.raises(AssertionError, match='Unexpected status code 500'):
            api_client.create_booking(payload)

@allure.feature("Test Booking")
@allure.title("Test create booking without total price in data")
def test_create_booking_without_totalprice(generate_random_booking_data_without_total_price, api_client):
    with allure.step("Assert response status code without total price in request body"):
        payload = generate_random_booking_data_without_total_price
        with pytest.raises(AssertionError, match='Unexpected status code 500'):
            api_client.create_booking(payload)