from typing import Any, cast

import httpx


def test_get_created_booking(
    booker_client: httpx.Client,
    created_booking: tuple[int, dict[str, Any]],
) -> None:
    booking_id, booking_request = created_booking

    response = booker_client.get(f"/booking/{booking_id}")

    assert response.status_code == 200
    booking = cast(dict[str, Any], response.json())

    assert booking["firstname"] == booking_request["firstname"]
    assert booking["lastname"] == booking_request["lastname"]
    assert booking["totalprice"] == booking_request["totalprice"]
    assert booking["depositpaid"] == booking_request["depositpaid"]

    booking_dates = cast(dict[str, str], booking["bookingdates"])
    expected_booking_dates = cast(dict[str, str], booking_request["bookingdates"])

    assert booking_dates["checkin"] == expected_booking_dates["checkin"]
    assert booking_dates["checkout"] == expected_booking_dates["checkout"]
    assert booking["additionalneeds"] == booking_request["additionalneeds"]
