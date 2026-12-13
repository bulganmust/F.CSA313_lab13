import pytest
from booking_ai import request_allowed


@pytest.mark.parametrize("available,requested,expected", [
    (5, 1, True),
    (5, 5, True),
    (5, 6, False),
    (0, 1, False),
    (5, 0, False),
    (5, -1, False),
    (-1, 1, False),
    (1, 1, True),
    (100, 99, True),
])
def test_passenger_capacity(available, requested, expected):
    assert request_allowed(
        "PASSENGER", "OPEN", True,
        available_seats=available,
        passenger_count=requested,
    ) is expected


@pytest.mark.parametrize("available,requested,expected", [
    (50, 10, True),
    (50, 50, True),
    (50, 50.1, False),
    (0, 1, False),
    (50, 0, False),
    (50, -1, False),
    (-1, 1, False),
    (0.5, 0.5, True),
    (10.5, 10.4, True),
    (10.5, 10.6, False),
])
def test_cargo_capacity(available, requested, expected):
    assert request_allowed(
        "CARGO", "OPEN", True,
        available_weight=available,
        cargo_weight=requested,
    ) is expected


@pytest.mark.parametrize("status", [
    "CLOSED", "CANCELLED", "FULL",
    "open", "", None, True, 1,
])
def test_invalid_status(status):
    assert request_allowed(
        "PASSENGER", status, True, 5, 1
    ) is False


@pytest.mark.parametrize("kind", [
    "DELIVERY", "TAXI", "passenger",
    "", None, True, 1,
])
def test_invalid_request_type(kind):
    assert request_allowed(
        kind, "OPEN", True, 5, 1
    ) is False


@pytest.mark.parametrize("route", [
    False, None, 0, 1, "True", [], {},
])
def test_invalid_route(route):
    assert request_allowed(
        "PASSENGER", "OPEN", route, 5, 1
    ) is False


@pytest.mark.parametrize("field", [
    "available_seats", "passenger_count",
])
@pytest.mark.parametrize("value", [
    True, False, None, "2", 1.5, -1,
])
def test_invalid_passenger_fields(field, value):
    data = {
        "available_seats": 5,
        "passenger_count": 1,
    }
    data[field] = value
    assert request_allowed(
        "PASSENGER", "OPEN", True, **data
    ) is False


@pytest.mark.parametrize("field", [
    "available_weight", "cargo_weight",
])
@pytest.mark.parametrize("value", [
    True, False, None, "10", -1,
    float("nan"), float("inf"), float("-inf"),
])
def test_invalid_cargo_fields(field, value):
    data = {
        "available_weight": 50,
        "cargo_weight": 10,
    }
    data[field] = value
    assert request_allowed(
        "CARGO", "OPEN", True, **data
    ) is False


def test_passenger_invalid_cargo_field():
    assert request_allowed(
        "PASSENGER", "OPEN", True,
        available_seats=5,
        passenger_count=1,
        available_weight=-1,
    ) is False


def test_cargo_invalid_passenger_field():
    assert request_allowed(
        "CARGO", "OPEN", True,
        available_seats=-1,
        available_weight=50,
        cargo_weight=10,
    ) is False


@pytest.mark.parametrize("kind", ["PASSENGER", "CARGO"])
def test_default_capacity(kind):
    assert request_allowed(
        kind, "OPEN", True
    ) is False


def test_large_integer_cargo():
    weight = 10 ** 400
    assert request_allowed(
        "CARGO", "OPEN", True,
        available_weight=weight,
        cargo_weight=weight,
    ) is True
