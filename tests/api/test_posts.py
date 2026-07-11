import httpx


def test_get_post_by_id(http_client: httpx.Client) -> None:
    response = http_client.get("/posts/1")

    assert response.status_code == 200
    expected_title = (
        "sunt aut facere repellat provident occaecati excepturi optio reprehenderit"
    )
    assert response.json() == {
        "userId": 1,
        "id": 1,
        "title": expected_title,
        "body": (
            "quia et suscipit\n"
            "suscipit recusandae consequuntur expedita et cum\n"
            "reprehenderit molestiae ut ut quas totam\n"
            "nostrum rerum est autem sunt rem eveniet architecto"
        ),
    }
