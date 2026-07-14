import os
from collections.abc import Iterator
from typing import Any, cast

import httpx
import pytest
from dotenv import load_dotenv

load_dotenv()


@pytest.fixture
def api_base_url() -> str:
    return os.getenv("API_BASE_URL", "https://jsonplaceholder.typicode.com")


@pytest.fixture
def api_timeout_seconds() -> float:
    return float(os.getenv("API_TIMEOUT_SECONDS", "10"))


@pytest.fixture
def http_client(
    api_base_url: str,
    api_timeout_seconds: float,
) -> Iterator[httpx.Client]:
    with httpx.Client(base_url=api_base_url, timeout=api_timeout_seconds) as client:
        yield client


@pytest.fixture
def booker_base_url() -> str:
    return os.getenv("BOOKER_BASE_URL", "https://restful-booker.herokuapp.com")


@pytest.fixture
def booker_client(
    booker_base_url: str,
    api_timeout_seconds: float,
) -> Iterator[httpx.Client]:
    with httpx.Client(base_url=booker_base_url, timeout=api_timeout_seconds) as client:
        yield client


@pytest.fixture
def auth_token(booker_client: httpx.Client) -> str:
    auth_request = {
        "username": os.getenv("BOOKER_USERNAME", "admin"),
        "password": os.getenv("BOOKER_PASSWORD", "password123"),
    }

    response = booker_client.post("/auth", json=auth_request)
    assert response.status_code == 200

    auth_response = cast(dict[str, Any], response.json())
    token = auth_response.get("token")
    assert isinstance(token, str) and token, "Auth response did not contain a token"

    return token


@pytest.fixture
def created_booking(
    booker_client: httpx.Client,
    auth_token: str,
) -> Iterator[tuple[int, dict[str, Any]]]:
    booking_request: dict[str, Any] = {
        "firstname": "Alina",
        "lastname": "Tester",
        "totalprice": 250,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2026-08-01",
            "checkout": "2026-08-05",
        },
        "additionalneeds": "Breakfast",
    }

    response = booker_client.post("/booking", json=booking_request)
    assert response.status_code == 200

    created_response = cast(dict[str, Any], response.json())
    booking_id = created_response.get("bookingid")
    assert isinstance(booking_id, int)

    try:
        yield booking_id, booking_request
    finally:
        delete_response = booker_client.delete(
            f"/booking/{booking_id}",
            headers={"Cookie": f"token={auth_token}"},
        )
        assert delete_response.status_code == 201
