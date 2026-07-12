import httpx


def test_get_post_by_id(http_client: httpx.Client) -> None:
    response = http_client.get("/posts/1")

    assert response.status_code == 200
    response_body = response.json()
    assert response_body["id"] == 1
    assert response_body["userId"] == 1
    assert isinstance(response_body["title"], str)
    assert response_body["title"]
    assert isinstance(response_body["body"], str)
    assert response_body["body"]
