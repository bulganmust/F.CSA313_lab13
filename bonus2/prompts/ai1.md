# AI1 - ChatGPT
Model: GPT-6.2
Date: 2026-12-14

## Prompt
Generate a comprehensive pytest test suite for booking_ai.py.

Business requirements:
- Only OPEN trips accept requests.
- Request type must be PASSENGER or CARGO.
- route_matched must be exactly True.
- Passenger count must be a positive integer within available seats.
- Cargo weight must be positive and finite within available capacity.
- Invalid input must return False without raising exceptions.
- Boolean values must not be accepted as numeric capacity.
- All capacity fields must have valid types and non-negative values.

Include normal, boundary, invalid input and business rule tests.
Aim for 100% line and branch coverage.
Do not modify booking_ai.py.
Do not use Hypothesis or Pynguin.
Return a complete runnable pytest file.

## Provided source

"""Intercity Carpooling request validation module."""

import math


def _is_valid_number(value: object) -> bool:
    """Check whether a value is a finite, non-negative number."""
    if type(value) is int:
        return value >= 0

    if type(value) is float:
        return math.isfinite(value) and value >= 0

    return False


def request_allowed(
    request_type: str,
    trip_status: str,
    route_matched: bool,
    available_seats: int = 0,
    passenger_count: int = 0,
    available_weight: int | float = 0,
    cargo_weight: int | float = 0,
) -> bool:
    """Validate a passenger or cargo request for an intercity trip.

    A request is allowed only when the trip is OPEN, the route
    matches, and the requested capacity is valid and available.

    Args:
        request_type: PASSENGER or CARGO.
        trip_status: Current status of the trip.
        route_matched: Whether the requested route matches.
        available_seats: Number of remaining passenger seats.
        passenger_count: Number of passengers requesting a ride.
        available_weight: Remaining cargo capacity in kilograms.
        cargo_weight: Requested cargo weight in kilograms.

    Returns:
        True if the request satisfies all validation rules.
        False if any input or business condition is invalid.
    """
    if type(trip_status) is not str or trip_status != "OPEN":
        return False

    if type(request_type) is not str:
        return False

    if request_type not in ("PASSENGER", "CARGO"):
        return False

    if route_matched is not True:
        return False

    if type(available_seats) is not int or available_seats < 0:
        return False

    if type(passenger_count) is not int or passenger_count < 0:
        return False

    if not _is_valid_number(available_weight):
        return False

    if not _is_valid_number(cargo_weight):
        return False

    if request_type == "PASSENGER":
        return 0 < passenger_count <= available_seats

    return 0 < cargo_weight <= available_weight

Output: tests_ai1/test_booking_ai.py
Limitation: AI1 had prior experiment context.
