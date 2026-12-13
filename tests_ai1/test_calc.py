"""AI-generated specification-based tests for calc.py."""

import pytest

from calc import letter_grade, gpa, scholarship, total_score


# 1. Letter grade: normal and boundary values

@pytest.mark.parametrize("score, expected", [
    (0, "F"),
    (35, "F"),
    (59.99, "F"),
    (60, "D"),
    (65, "D"),
    (69.99, "D"),
    (70, "C"),
    (75, "C"),
    (79.99, "C"),
    (80, "B"),
    (85, "B"),
    (89.99, "B"),
    (90, "A"),
    (95, "A"),
    (100, "A"),
])
def test_letter_grade_valid(score, expected):
    assert letter_grade(score) == expected


@pytest.mark.parametrize("score", [
    -1, -0.01, 100.01, 101
])
def test_letter_grade_invalid(score):
    with pytest.raises(ValueError):
        letter_grade(score)


# 2. GPA calculation

@pytest.mark.parametrize("scores, expected", [
    ([95], 4.0),
    ([85], 3.0),
    ([75], 2.0),
    ([65], 1.0),
    ([55], 0.0),
    ([100, 90], 4.0),
    ([95, 85, 75, 65, 55], 2.0),
    ([90, 80], 3.5),
    ([0, 100], 2.0),
    ([95, 95, 85], 11 / 3),
])
def test_gpa_valid(scores, expected):
    assert gpa(scores) == pytest.approx(expected)


def test_gpa_empty():
    with pytest.raises(ValueError):
        gpa([])


@pytest.mark.parametrize("scores", [
    [-1],
    [101],
    [95, -1],
    [80, 101],
])
def test_gpa_invalid_scores(scores):
    with pytest.raises(ValueError):
        gpa(scores)


def test_gpa_order_independent():
    assert gpa([95, 75, 85]) == pytest.approx(
        gpa([85, 95, 75])
    )


# 3. Scholarship rules and boundaries

@pytest.mark.parametrize(
    "gpa_val, credits, violation, expected",
    [
        (4.0, 20, False, 100),
        (3.8, 15, False, 100),
        (3.79, 15, False, 70),
        (3.8, 14, False, 70),
        (3.4, 12, False, 70),
        (3.39, 12, False, 50),
        (3.4, 11, False, 50),
        (3.0, 0, False, 50),
        (3.0, 15, False, 50),
        (2.99, 20, False, 0),
        (0.0, 0, False, 0),
        (4.0, 0, False, 50),
        (4.0, 20, True, 0),
        (3.5, 15, True, 0),
        (3.0, 10, True, 0),
    ],
)
def test_scholarship_rules(
    gpa_val, credits, violation, expected
):
    assert scholarship(
        gpa_val, credits, violation
    ) == expected


@pytest.mark.parametrize("gpa_val, credits", [
    (-0.01, 15),
    (4.01, 15),
    (3.5, -1),
    (-1, 0),
    (5, 20),
])
def test_scholarship_invalid(gpa_val, credits):
    with pytest.raises(ValueError):
        scholarship(gpa_val, credits, False)


# 4. Total score calculation

@pytest.mark.parametrize("values, expected", [
    ((0, 0, 0, 0, 0), 0),
    ((10, 40, 10, 10, 30), 100),
    ((5, 20, 5, 5, 15), 50),
    ((10, 0, 0, 0, 0), 10),
    ((0, 40, 0, 0, 0), 40),
    ((0, 0, 10, 0, 0), 10),
    ((0, 0, 0, 10, 0), 10),
    ((0, 0, 0, 0, 30), 30),
    ((8.5, 35.5, 9, 8, 25), 86),
])
def test_total_score_valid(values, expected):
    result = total_score(*values)
    assert result == pytest.approx(expected)
    assert 0 <= result <= 100


@pytest.mark.parametrize("values", [
    (-1, 20, 5, 5, 15),
    (11, 20, 5, 5, 15),
    (5, -1, 5, 5, 15),
    (5, 51, 5, 5, 15),
    (5, 20, -1, 5, 15),
    (5, 20, 11, 5, 15),
    (5, 20, 5, -1, 15),
    (5, 20, 5, 11, 15),
    (5, 20, 5, 5, -1),
    (5, 20, 5, 5, 31),
])
def test_total_score_invalid(values):
    with pytest.raises(ValueError):
        total_score(*values)


@pytest.mark.xfail(strict=True, reason="Known bug: lab scores above 40 are accepted")
def test_lab_above_specification_limit():
    with pytest.raises(ValueError):
        total_score(0, 41, 0, 0, 0)


@pytest.mark.xfail(strict=True, reason="Known bug: lab scores above 40 are accepted")
def test_total_score_rejects_excessive_total():
    with pytest.raises(ValueError):
        total_score(10, 50, 10, 10, 30)


# Iteration 2: stronger boundary assertions

@pytest.mark.parametrize("score, expected", [
    (59.999, "F"),
    (60.001, "D"),
    (69.999, "D"),
    (70.001, "C"),
    (79.999, "C"),
    (80.001, "B"),
    (89.999, "B"),
    (90.001, "A"),
])
def test_grade_near_thresholds(score, expected):
    assert letter_grade(score) == expected


@pytest.mark.parametrize("value, credit, expected", [
    (3.7999, 15, 70),
    (3.8001, 15, 100),
    (3.3999, 12, 50),
    (3.4001, 12, 70),
    (2.9999, 15, 0),
    (3.0001, 15, 50),
])
def test_scholarship_near_thresholds(value, credit, expected):
    assert scholarship(value, credit, False) == expected


def test_gpa_repeated_dataset():
    values = [90, 80, 70, 60, 50]
    assert gpa(values * 3) == pytest.approx(gpa(values))


def test_total_score_increment():
    original = total_score(5, 20, 5, 5, 15)
    increased = total_score(5, 21, 5, 5, 15)
    assert increased - original == 1
