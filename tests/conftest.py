import os
from collections.abc import Iterator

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
