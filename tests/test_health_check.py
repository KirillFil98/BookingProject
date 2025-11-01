import allure
import pytest
import requests

@allure.feature("Test Ping")
@allure.title("Test connection")
def test_ping(api_client):
    status_code = api_client.ping()
    assert status_code == 201, f"Unexpected status code {status_code}"

@allure.feature("Test Ping")
@allure.title("Test server unavailability")
def test_ping_server_unavailable(api_client, mocker):
    mocker.patch.object(api_client.session, 'get', side_effect=Exception("Server unavailable"))
    with pytest.raises(Exception, match="Server unavailable"):
        api_client.ping()

@allure.feature("Test Ping")
@allure.title("Test wrong HTTP method")
def test_ping_wrong_http_method(api_client, mocker):
    mock_response = mocker.Mock()
    mock_response.status_code = 405
    mocker.patch.object(api_client.session, 'get', return_value=mock_response)
    with pytest.raises(Exception, match="Expected status code 201 but got 405"):
        api_client.ping()

@allure.feature("Test Ping")
@allure.title("Test server error")
def test_ping_internet_server_error(api_client, mocker):
    mock_response = mocker.Mock()
    mock_response.status_code = 500
    mocker.patch.object(api_client.session, 'get', return_value=mock_response)
    with pytest.raises(Exception, match="Expected status code 201 but got 500"):
        api_client.ping()

@allure.feature("Test Ping")
@allure.title("Test wrong URL")
def test_ping_wrong_url(api_client, mocker):
    mock_response = mocker.Mock()
    mock_response.status_code = 404
    mocker.patch.object(api_client.session, 'get', return_value=mock_response)
    with pytest.raises(Exception, match="Expected status code 201 but got 404"):
        api_client.ping()

@allure.feature("Test Ping")
@allure.title("Test connection with different success code")
def test_ping_different_success_code(api_client, mocker):
    mock_response = mocker.Mock()
    mock_response.status_code = 200
    mocker.patch.object(api_client.session, 'get', return_value=mock_response)
    with pytest.raises(Exception, match="Expected status code 201 but got 200"):
        api_client.ping()

@allure.feature("Test Ping")
@allure.title("Test timeout")
def test_ping_timeout(api_client, mocker):
    mocker.patch.object(api_client.session, 'get', side_effect=requests.Timeout)
    with pytest.raises(requests.Timeout):
        api_client.ping()