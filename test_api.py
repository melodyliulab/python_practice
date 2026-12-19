import requests
import pytest

test_url = "https://api.freeapi.app/api/v1"
test_method_get = "GET"
test_method_post = "POST"
test_method_put = "PUT"
test_method_delete = "DELETE"

test_headers = {"Content-Type": "application/json"}

def test_register_user():
    test_endpoint = "/users/register"
    test_data = {
    "email": "user1.email@domain.com",
    "password": "test@1234",
    "role": "ADMIN",
    "username": "cutejohn"
    }

    test_response = requests.request(test_method_post, test_url + test_endpoint, headers=test_headers, json=test_data)
    assert test_response.status_code == 409 and test_response.json()['success'] == False

def test_login_user():
    test_endpoint = "/users/login"
    test_data = {
    "username": "cutejohn",
    "password": "test@1234"
    }

    test_response = requests.request(test_method_post, test_url + test_endpoint, headers=test_headers, json=test_data)
    assert test_response.status_code == 200 and test_response.json()['success'] == True


