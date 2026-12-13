"""Comprehensive pytest suite for booking_ai.py."""

import math
import pytest

from booking_ai import _is_valid_number, request_allowed


class TestIsValidNumber:
    """Direct and boundary tests for _is_valid_number."""

    @pytest.mark.parametrize("value", [0, 1, 42, 0.0, 0.5, 25.75])
    def test_valid_non_negative_finite_numbers(self, value: int | float) -> None:
        assert _is_valid_number(value) is True

    @pytest.mark.parametrize(
        "value",
        [
            -1,
            -100,
            -0.01,
            -10.5,
            float("inf"),
            float("-inf"),
            float("nan"),
        ],
    )
    def test_negative_or_non_finite_numbers_rejected(self, value: float) -> None:
        assert _is_valid_number(value) is False

    @pytest.mark.parametrize(
        "value",
        [
            True,
            False,
            "0",
            "10.5",
            None,
            [],
            {},
            (1,),
            object(),
        ],
    )
    def test_non_numeric_and_boolean_values_rejected(self, value: object) -> None:
        assert _is_valid_number(value) is False


class TestNormalRequests:
    """Normal valid passenger and cargo booking scenarios."""

    def test_valid_passenger_request_with_defaults(self) -> None:
        allowed = request_allowed(
            request_type="PASSENGER",
            trip_status="OPEN",
            route_matched=True,
            available_seats=4,
            passenger_count=2,
        )
        assert allowed is True

    def test_valid_cargo_request_with_int_weight(self) -> None:
        allowed = request_allowed(
            request_type="CARGO",
            trip_status="OPEN",
            route_matched=True,
            available_weight=50,
            cargo_weight=20,
        )
        assert allowed is True

    def test_valid_cargo_request_with_float_weight(self) -> None:
        allowed = request_allowed(
            request_type="CARGO",
            trip_status="OPEN",
            route_matched=True,
            available_weight=32.5,
            cargo_weight=12.25,
        )
        assert allowed is True

    def test_passenger_request_ignores_invalid_unused_cargo_weight(self) -> None:
        # Branch coverage: PASSENGER returns early before cargo_weight comparison,
        # while still validating capacity field types/non-negativity.
        allowed = request_allowed(
            request_type="PASSENGER",
            trip_status="OPEN",
            route_matched=True,
            available_seats=3,
            passenger_count=1,
            available_weight=0,
            cargo_weight=0,
        )
        assert allowed is True

    def test_cargo_request_ignores_zero_unused_passenger_count(self) -> None:
        allowed = request_allowed(
            request_type="CARGO",
            trip_status="OPEN",
            route_matched=True,
            available_seats=0,
            passenger_count=0,
            available_weight=100.0,
            cargo_weight=15.0,
        )
        assert allowed is True


class TestBoundaryConditions:
    """Exact boundary values for seats, passenger count, and cargo weight."""

    def test_passenger_exact_seat_capacity_allowed(self) -> None:
        assert (
            request_allowed(
                request_type="PASSENGER",
                trip_status="OPEN",
                route_matched=True,
                available_seats=3,
                passenger_count=3,
            )
            is True
        )

    def test_passenger_one_above_seat_capacity_rejected(self) -> None:
        assert (
            request_allowed(
                request_type="PASSENGER",
                trip_status="OPEN",
                route_matched=True,
                available_seats=3,
                passenger_count=4,
            )
            is False
        )

    def test_passenger_count_zero_rejected_even_when_seats_available(self) -> None:
        assert (
            request_allowed(
                request_type="PASSENGER",
                trip_status="OPEN",
                route_matched=True,
                available_seats=4,
                passenger_count=0,
            )
            is False
        )

    def test_passenger_count_one_with_one_seat_allowed(self) -> None:
        assert (
            request_allowed(
                request_type="PASSENGER",
                trip_status="OPEN",
                route_matched=True,
                available_seats=1,
                passenger_count=1,
            )
            is True
        )

    def test_cargo_exact_weight_capacity_allowed(self) -> None:
        assert (
            request_allowed(
                request_type="CARGO",
                trip_status="OPEN",
                route_matched=True,
                available_weight=25.5,
                cargo_weight=25.5,
            )
            is True
        )

    def test_cargo_slightly_above_weight_capacity_rejected(self) -> None:
        assert (
            request_allowed(
                request_type="CARGO",
                trip_status="OPEN",
                route_matched=True,
                available_weight=25.5,
                cargo_weight=25.51,
            )
            is False
        )

    def test_cargo_weight_zero_rejected_even_when_capacity_available(self) -> None:
        assert (
            request_allowed(
                request_type="CARGO",
                trip_status="OPEN",
                route_matched=True,
                available_weight=50.0,
                cargo_weight=0.0,
            )
            is False
        )

    def test_default_arguments_reject_request(self) -> None:
        assert (
            request_allowed(
                request_type="PASSENGER",
                trip_status="OPEN",
                route_matched=True,
            )
            is False
        )


class TestBusinessRulesAndInvalidInputs:
    """Business rules, boolean guards, and malformed input handling."""

    @pytest.mark.parametrize(
        "trip_status",
        ["CLOSED", "CANCELLED", "COMPLETED", "PENDING", "open", " OPEN", "", None, 1, True],
    )
    def test_non_open_or_non_string_trip_status_rejected(self, trip_status: object) -> None:
        assert (
            request_allowed(
                request_type="PASSENGER",
                trip_status=trip_status,  # type: ignore[arg-type]
                route_matched=True,
                available_seats=4,
                passenger_count=1,
            )
            is False
        )

    @pytest.mark.parametrize(
        "request_type",
        [
            "PARCEL",
            "passenger",
            "cargo",
            "BOTH",
            "",
            None,
            123,
            True,
            ["PASSENGER"],
        ],
    )
    def test_invalid_request_type_rejected(self, request_type: object) -> None:
        assert (
            request_allowed(
                request_type=request_type,  # type: ignore[arg-type]
                trip_status="OPEN",
                route_matched=True,
                available_seats=4,
                passenger_count=1,
                available_weight=50,
                cargo_weight=10,
            )
            is False
        )

    @pytest.mark.parametrize(
        "route_matched",
        [False, 1, 0, "True", "true", None, []],
    )
    def test_route_matched_must_be_exact_true(self, route_matched: object) -> None:
        assert (
            request_allowed(
                request_type="PASSENGER",
                trip_status="OPEN",
                route_matched=route_matched,  # type: ignore[arg-type]
                available_seats=4,
                passenger_count=1,
            )
            is False
        )

    @pytest.mark.parametrize(
        "available_seats",
        [-1, -5, True, False, 2.0, "2", None],
    )
    def test_invalid_available_seats_rejected(self, available_seats: object) -> None:
        assert (
            request_allowed(
                request_type="PASSENGER",
                trip_status="OPEN",
                route_matched=True,
                available_seats=available_seats,  # type: ignore[arg-type]
                passenger_count=1,
            )
            is False
        )

    @pytest.mark.parametrize(
        "passenger_count",
        [-1, -2, True, False, 1.0, "1", None],
    )
    def test_invalid_passenger_count_rejected(self, passenger_count: object) -> None:
        assert (
            request_allowed(
                request_type="PASSENGER",
                trip_status="OPEN",
                route_matched=True,
                available_seats=4,
                passenger_count=passenger_count,  # type: ignore[arg-type]
            )
            is False
        )

    @pytest.mark.parametrize(
        "available_weight",
        [-0.1, -10, float("inf"), float("-inf"), float("nan"), True, False, "20", None],
    )
    def test_invalid_available_weight_rejected(self, available_weight: object) -> None:
        assert (
            request_allowed(
                request_type="CARGO",
                trip_status="OPEN",
                route_matched=True,
                available_weight=available_weight,  # type: ignore[arg-type]
                cargo_weight=1.0,
            )
            is False
        )

    @pytest.mark.parametrize(
        "cargo_weight",
        [-0.1, -5, float("inf"), float("-inf"), float("nan"), True, False, "5", None],
    )
    def test_invalid_cargo_weight_rejected(self, cargo_weight: object) -> None:
        assert (
            request_allowed(
                request_type="CARGO",
                trip_status="OPEN",
                route_matched=True,
                available_weight=20.0,
                cargo_weight=cargo_weight,  # type: ignore[arg-type]
            )
            is False
        )

    @pytest.mark.parametrize(
        "kwargs",
        [
            {"available_seats": True, "passenger_count": True},
            {"available_weight": True, "cargo_weight": True},
            {"available_seats": False, "passenger_count": 1},
            {"available_weight": False, "cargo_weight": 0.5},
        ],
    )
    def test_booleans_never_accepted_as_numeric_capacity(self, kwargs: dict[str, object]) -> None:
        req_type = "CARGO" if "available_weight" in kwargs else "PASSENGER"
        result = request_allowed(
            request_type=req_type,
            trip_status="OPEN",
            route_matched=True,
            **kwargs,  # type: ignore[arg-type]
        )
        assert result is False