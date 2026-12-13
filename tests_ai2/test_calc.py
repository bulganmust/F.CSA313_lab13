"""Comprehensive pytest test suite for calc.py based on its docstring oracle."""

from pathlib import Path
import sys
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))

import calc  # noqa: E402


# ---------------------------------------------------------------------------
# letter_grade tests
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("score", "expected"),
    [
        # Boundary values: F (0 to <60)
        (0, "F"),
        (0.0, "F"),
        (1, "F"),
        (59, "F"),
        (59.99, "F"),
        # Boundary values: D (60 to <70)
        (60, "D"),
        (60.0, "D"),
        (65, "D"),
        (69.99, "D"),
        # Boundary values: C (70 to <80)
        (70, "C"),
        (70.0, "C"),
        (75, "C"),
        (79.99, "C"),
        # Boundary values: B (80 to <90)
        (80, "B"),
        (80.0, "B"),
        (85, "B"),
        (89.99, "B"),
        # Boundary values: A (90 to 100)
        (90, "A"),
        (90.0, "A"),
        (95, "A"),
        (100, "A"),
        (100.0, "A"),
    ],
)
def test_letter_grade_valid_and_boundaries(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize("invalid_score", [-0.01, -1, -100, 100.01, 101, 150])
def test_letter_grade_out_of_range_raises(invalid_score):
    with pytest.raises(ValueError):
        calc.letter_grade(invalid_score)


# ---------------------------------------------------------------------------
# gpa tests
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("scores", "expected_gpa"),
    [
        # Single grade boundaries
        ([100], 4.0),   # A -> 4
        ([90], 4.0),    # A -> 4
        ([85], 3.0),    # B -> 3
        ([75], 2.0),    # C -> 2
        ([65], 1.0),    # D -> 1
        ([50], 0.0),    # F -> 0
        ([0], 0.0),     # F -> 0
        # Mixed grades (4 + 3 + 2 + 1 + 0) / 5 = 2.0
        ([95, 82, 73, 61, 40], 2.0),
        # Non-exact average: (4 + 3) / 2 = 3.5
        ([92, 88], 3.5),
        # Decimal boundary scores
        ([89.99, 79.99, 69.99, 59.99], (3 + 2 + 1 + 0) / 4),
    ],
)
def test_gpa_valid(scores, expected_gpa):
    assert calc.gpa(scores) == pytest.approx(expected_gpa)


@pytest.mark.parametrize("empty_scores", [[], ()])
def test_gpa_empty_raises(empty_scores):
    with pytest.raises(ValueError):
        calc.gpa(empty_scores)


@pytest.mark.parametrize("bad_scores", [[-1, 90], [80, 101], [105]])
def test_gpa_invalid_score_propagates_value_error(bad_scores):
    with pytest.raises(ValueError):
        calc.gpa(bad_scores)


# ---------------------------------------------------------------------------
# scholarship tests
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("gpa_val", "credits", "has_violation", "expected"),
    [
        # Violation overrides high GPA and credits
        (4.0, 20, True, 0),
        (3.9, 15, True, 0),
        (3.5, 12, True, 0),
        (3.2, 10, True, 0),
        # 100% tier: gpa >= 3.8 and credits >= 15
        (3.8, 15, False, 100),
        (4.0, 18, False, 100),
        # 3.8 GPA with credits < 15 falls through to 70% tier (since credits >= 12)
        (3.8, 14, False, 70),
        (3.8, 12, False, 70),
        # 3.8 GPA with credits < 12 falls through to 50% tier (since gpa >= 3.0)
        (3.8, 11, False, 50),
        (3.8, 0, False, 50),
        # 70% tier: gpa >= 3.4 and credits >= 12 (and not 100% tier)
        (3.4, 12, False, 70),
        (3.79, 15, False, 70),
        # 3.4 GPA with credits < 12 falls through to 50% tier (since gpa >= 3.0)
        (3.4, 11, False, 50),
        (3.4, 0, False, 50),
        # 50% tier: gpa >= 3.0 (and not 100% or 70% tier)
        (3.0, 0, False, 50),
        (3.0, 15, False, 50),
        (3.39, 20, False, 50),
        # 0% tier: gpa < 3.0 without violation
        (2.99, 20, False, 0),
        (0.0, 15, False, 0),
        (0.0, 0, False, 0),
    ],
)
def test_scholarship_tiers_and_boundaries(gpa_val, credits, has_violation, expected):
    assert calc.scholarship(gpa_val, credits, has_violation) == expected


@pytest.mark.parametrize(
    ("gpa_val", "credits", "has_violation"),
    [
        (-0.01, 15, False),
        (-1.0, 10, True),
        (4.01, 15, False),
        (5.0, 12, False),
        (3.5, -1, False),
        (4.0, -0.5, True),
    ],
)
def test_scholarship_invalid_inputs_raise(gpa_val, credits, has_violation):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, has_violation)


# ---------------------------------------------------------------------------
# total_score tests
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("att", "lab", "quiz1", "quiz2", "exam", "expected"),
    [
        # Minimum boundaries (all 0)
        (0, 0, 0, 0, 0, 0),
        # Maximum boundaries per spec (10 + 40 + 10 + 10 + 30 = 100)
        (10, 40, 10, 10, 30, 100),
        # Typical mid-range scores
        (8, 32, 7, 9, 24, 80),
        (10, 25, 8, 6, 18, 67),
        # Decimal inputs within bounds
        (9.5, 35.5, 8.5, 7.5, 25.0, 86.0),
    ],
)
def test_total_score_valid_and_boundaries(att, lab, quiz1, quiz2, exam, expected):
    result = calc.total_score(att, lab, quiz1, quiz2, exam)
    assert result == pytest.approx(expected)
    assert 0 <= result <= 100


@pytest.mark.parametrize(
    ("att", "lab", "quiz1", "quiz2", "exam"),
    [
        # Invalid attendance (0-10)
        (-0.1, 20, 5, 5, 15),
        (10.1, 20, 5, 5, 15),
        # Invalid lab (spec: 0-40)
        (5, -0.1, 5, 5, 15),
        (5, 40.1, 5, 5, 15),
        (10, 45, 10, 10, 30),
        # Invalid quiz1 (0-10)
        (5, 20, -1, 5, 15),
        (5, 20, 10.1, 5, 15),
        # Invalid quiz2 (0-10)
        (5, 20, 5, -0.1, 15),
        (5, 20, 5, 11, 15),
        # Invalid exam (0-30)
        (5, 20, 5, 5, -1),
        (5, 20, 5, 5, 30.1),
    ],
)
def test_total_score_invalid_components_raise(att, lab, quiz1, quiz2, exam):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)