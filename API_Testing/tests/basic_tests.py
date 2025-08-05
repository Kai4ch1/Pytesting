# Phoenix Protocol: API_Testing/Tests/basic_tests.py
# This file contains all API tests from Level 1 and Level 2.

import pytest
# Correct import path: 'api' is a direct sub-package from the API_Testing root
from API_Testing.api.client import APIClient


@pytest.fixture
def api_client():
    """
    Pytest fixture to provide an APIClient instance to tests.
    This ensures each test gets a fresh client or shared setup if needed.
    """
    return APIClient()


def test_get_posts(api_client):
    """
    Tests fetching a list of posts from the API.
    Verifies status code, response type, and data presence.
    """
    response = api_client.get("/posts")
    assert response.status_code == 200, \
        f"Expected status code 200, but got {response.status_code}"
    data = response.json()
    assert isinstance(data, list), \
        f"Expected a list response, but got {type(data)}"
    assert len(data) > 0, \
        f"Expected non-empty list of posts, but got {len(data)} items"
    print("\nTests 'test_get_posts' passed successfully!")


def test_send_post_request(api_client):
    """
    Tests creating a new resource using a POST request.
    Verifies status code, presence of ID, and data integrity.
    """
    payload_json = {
        "title": "foo",
        "body": "bar",
        "userId": 1
    }
    response = api_client.post("/posts", payload=payload_json)
    assert response.status_code == 201, \
        f"Expected status code 201 (Created), but got {response.status_code} instead."
    response_data = response.json()

    assert "id" in response_data, "Response does not contain 'id' field."
    assert isinstance(response_data["id"], int), "Expected 'id' to be an integer."
    assert response_data["title"] == payload_json["title"], "Title mismatch in POST response."
    assert response_data["body"] == payload_json["body"], "Body mismatch in POST response."
    assert response_data["userId"] == payload_json["userId"], "UserId mismatch in POST response."
    print("\nTests 'test_send_post_request' passed successfully!")


def test_send_put_by_id(api_client):
    """
    Tests updating an existing resource using a PUT request.
    Targets a reliable ID (1) on jsonplaceholder.typicode.com.
    Verifies status code and updated data.
    """
    resource_id = 1  # Using a known existing ID for jsonplaceholder
    updated_payload = {
        "id": resource_id,
        "title": "updated title by Commander",
        "body": "this body has been updated",
        "userId": 1  # Keeping userId consistent for this test
    }
    response = api_client.put(f"/posts/{resource_id}", payload=updated_payload)
    assert response.status_code == 200, \
        f"Expected status code 200 (OK), but got {response.status_code}"

    response_data = response.json()
    assert isinstance(response_data, dict), "Expected a dictionary response for PUT."
    assert "id" in response_data, "Response data missing 'id' field for PUT."
    assert response_data["id"] == resource_id, \
        f"Expected ID {resource_id}, but got {response_data['id']} in PUT response."
    assert response_data["title"] == updated_payload["title"], "Title mismatch in PUT response."
    assert response_data["body"] == updated_payload["body"], "Body mismatch in PUT response."
    assert response_data["userId"] == updated_payload["userId"], "UserId mismatch in PUT response."
    print(f"\nTests 'test_send_put_by_id' passed successfully! Updated ID: {resource_id}")


def test_delete_request(api_client):
    """
    Tests deleting a resource using a DELETE request.
    Targets a reliable ID (1) on jsonplaceholder.typicode.com.
    Verifies status code and empty response.
    """
    resource_id = 1  # Using a known existing ID for jsonplaceholder
    response = api_client.delete(f"/posts/{resource_id}", payload={}) # Payload can be empty for DELETE

    # jsonplaceholder returns 200 for DELETE, some APIs return 204 (No Content)
    assert response.status_code in [200, 204], \
        f"Expected status code 200 or 204 for DELETE, but got {response.status_code}"
    response_data = response.json()
    assert response_data == {}, \
        f"Expected empty JSON response, but got {response_data}"
    print(f"\nTests 'test_delete_request' passed successfully! Deleted ID: {resource_id}")


def test_invalid_endpoint(api_client):
    """
    Tests GET request to a non-existent API endpoint.
    Verifies 404 Not Found status code.
    """
    response = api_client.get("/endpoint+doesn`t+exists")
    assert response.status_code == 404, \
        f"Expected 404 Not Found, but got {response.status_code}"
    print("\nTests 'test_invalid_endpoint' passed successfully!")


def test_post_to_invalid_endpoint_with_data(api_client):
    """
    Tests POST request to an endpoint that does not accept POST or is invalid.
    Verifies 404 Not Found or 405 Method Not Allowed status code.
    """
    invalid_endpoint = '/users/1'  # Typically a GET/PUT endpoint for a specific user
    payload = {"data": "invalid"}

    # Corrected: endpoint is a string, payload uses keyword argument
    response = api_client.post(invalid_endpoint, payload=payload)
    assert response.status_code in [404, 405], \
        f"Expected status code 404 or 405, but got {response.status_code}"

    print("\nTests 'test_post_to_invalid_endpoint_with_data' passed successfully!")


@pytest.mark.parametrize("user_id", [1, 2, 3])
def test_get_posts_by_user(api_client, user_id):
    """
    Tests fetching posts for specific users using parameterized data.
    Verifies status code, response structure, and user ID in each post.
    """
    # Use "userId" as the query parameter key to match jsonplaceholder
    response = api_client.get("/posts", params={"userId": user_id})

    assert response.status_code == 200, \
        f"Expected status code 200 for user_id {user_id}, but got {response.status_code}"

    # Assign parsed JSON to a local variable (e.g., response_data)
    response_data = response.json()
    assert isinstance(response_data, list), \
        f"Expected a list response for user_id {user_id}, but got {type(response_data)}"

    assert len(response_data) > 0, \
        f"Expected non-empty list of posts for user_id {user_id}, but got an empty list"

    # Verify that ALL posts in the response belong to the specific user_id
    for post in response_data:
        assert "userId" in post, f"Post missing 'userId' for user_id {user_id}"
        assert post["userId"] == user_id, \
            f"Expected user ID {user_id}, but got {post['userId']} in post"

    print(f"\nTests 'test_get_posts_by_user' for user_id {user_id} passed successfully!")