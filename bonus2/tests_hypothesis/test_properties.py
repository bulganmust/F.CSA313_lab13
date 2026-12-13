import pytest
from hypothesis import given, strategies as st
from booking_ai import request_allowed


counts = st.integers(min_value=0, max_value=10000)

weights = st.one_of(
    st.integers(min_value=0, max_value=10000),
    st.floats(
        min_value=0,
        max_value=10000,
        allow_nan=False,
        allow_infinity=False,
    ),
)

invalid_numbers = st.one_of(
    st.none(),
    st.booleans(),
    st.text(),
    st.integers(max_value=-1),
    st.sampled_from([
        float("nan"),
        float("inf"),
        float("-inf"),
        -0.5,
    ]),
)


# 1. Passenger capacity property
@given(available=counts, requested=counts)
def test_passenger_capacity(available, requested):
    result = request_allowed(
        "PASSENGER", "OPEN", True,
        available_seats=available,
        passenger_count=requested,
    )
    assert result is (0 < requested <= available)


# 2. Cargo capacity property
@given(available=weights, requested=weights)
def test_cargo_capacity(available, requested):
    result = request_allowed(
        "CARGO", "OPEN", True,
        available_weight=available,
        cargo_weight=requested,
    )
    assert result is (0 < requested <= available)


# 3. Invalid trip status
@given(status=st.text().filter(lambda x: x != "OPEN"))
def test_invalid_status(status):
    assert request_allowed(
        "PASSENGER", status, True, 5, 1
    ) is False


# 4. Invalid request type
@given(kind=st.text().filter(
    lambda x: x not in ("PASSENGER", "CARGO")
))
def test_invalid_request_type(kind):
    assert request_allowed(
        kind, "OPEN", True, 5, 1
    ) is False


# 5. Route must match exactly
@given(route=st.one_of(
    st.none(), st.integers(), st.text(), st.just(False)
))
def test_invalid_route(route):
    assert request_allowed(
        "PASSENGER", "OPEN", route, 5, 1
    ) is False


# 6. Invalid passenger data
@pytest.mark.parametrize(
    "field", ["available_seats", "passenger_count"]
)
@given(value=invalid_numbers)
def test_invalid_passenger_fields(field, value):
    data = {
        "available_seats": 5,
        "passenger_count": 1,
    }
    data[field] = value

    assert request_allowed(
        "PASSENGER", "OPEN", True, **data
    ) is False


# 7. Invalid cargo data
@pytest.mark.parametrize(
    "field", ["available_weight", "cargo_weight"]
)
@given(value=invalid_numbers)
def test_invalid_cargo_fields(field, value):
    data = {
        "available_weight": 50,
        "cargo_weight": 10,
    }
    data[field] = value

    assert request_allowed(
        "CARGO", "OPEN", True, **data
    ) is False


# 8. Passenger monotonicity
@given(
    requested=st.integers(min_value=1, max_value=1000),
    extra=counts,
)
def test_passenger_monotonicity(requested, extra):
    assert request_allowed(
        "PASSENGER", "OPEN", True,
        requested + extra, requested
    ) is True


# 9. Cargo monotonicity
@given(
    requested=st.integers(min_value=1, max_value=1000),
    extra=counts,
)
def test_cargo_monotonicity(requested, extra):
    assert request_allowed(
        "CARGO", "OPEN", True,
        available_weight=requested + extra,
        cargo_weight=requested,
    ) is True


# 10. Invalid input types
@given(value=st.one_of(
    st.none(), st.booleans(), st.integers()
))
def test_invalid_request_and_status_types(value):
    assert request_allowed(
        value, "OPEN", True, 5, 1
    ) is False

    assert request_allowed(
        "PASSENGER", value, True, 5, 1
    ) is False


# 11. Return type invariant
@given(
    kind=st.sampled_from(["PASSENGER", "CARGO"]),
    seats=counts,
    passengers=counts,
    capacity=weights,
    cargo=weights,
)
def test_boolean_return(
    kind, seats, passengers, capacity, cargo
):
    result = request_allowed(
        kind, "OPEN", True,
        seats, passengers, capacity, cargo
    )
    assert type(result) is bool
