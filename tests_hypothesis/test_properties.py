import pytest
from hypothesis import given, settings, example
from hypothesis import strategies as st

from calc import letter_grade, gpa, scholarship, total_score


scores = st.integers(min_value=0, max_value=100)
gpas = st.integers(min_value=0, max_value=400).map(
    lambda x: x / 100
)
credits = st.integers(min_value=0, max_value=100)

grade_points = {
    "A": 4,
    "B": 3,
    "C": 2,
    "D": 1,
    "F": 0,
}


def expected_grade(score):
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    if score >= 60:
        return "D"
    return "F"


# P1: Output domain
@settings(max_examples=200)
@given(scores)
def test_grade_output_domain(score):
    assert letter_grade(score) in grade_points


# P2: Specification oracle
@settings(max_examples=200)
@given(scores)
def test_grade_matches_specification(score):
    assert letter_grade(score) == expected_grade(score)


# P3: Monotonicity
@settings(max_examples=200)
@given(scores, scores)
def test_grade_monotonicity(a, b):
    low, high = sorted((a, b))
    assert grade_points[letter_grade(low)] <= \
        grade_points[letter_grade(high)]


# P4: Exception contract
@given(st.one_of(
    st.integers(max_value=-1),
    st.integers(min_value=101),
))
def test_grade_invalid_score(score):
    with pytest.raises(ValueError):
        letter_grade(score)


# P5: GPA range
@settings(max_examples=200)
@given(st.lists(scores, min_size=1, max_size=30))
def test_gpa_range(values):
    assert 0 <= gpa(values) <= 4


# P6: GPA oracle
@settings(max_examples=200)
@given(st.lists(scores, min_size=1, max_size=30))
def test_gpa_matches_specification(values):
    expected = sum(
        grade_points[expected_grade(x)] for x in values
    ) / len(values)
    assert gpa(values) == pytest.approx(expected, abs=0.005)


# P7: Metamorphic property
@settings(max_examples=200)
@given(st.lists(scores, min_size=1, max_size=30))
def test_gpa_order_independent(values):
    assert gpa(values) == pytest.approx(
        gpa(list(reversed(values)))
    )


# P8: Scholarship output domain
@settings(max_examples=200)
@given(gpas, credits, st.booleans())
def test_scholarship_output_domain(value, credit, violation):
    assert scholarship(value, credit, violation) in {
        0, 50, 70, 100
    }


# P9: Violation rule
@settings(max_examples=200)
@given(gpas, credits)
def test_scholarship_violation_rule(value, credit):
    assert scholarship(value, credit, True) == 0


# P10: Scholarship specification
@settings(max_examples=500)
@given(gpas, credits, st.booleans())
def test_scholarship_matches_specification(
    value, credit, violation
):
    if violation:
        expected = 0
    elif value >= 3.8 and credit >= 15:
        expected = 100
    elif value >= 3.4 and credit >= 12:
        expected = 70
    elif value >= 3.0:
        expected = 50
    else:
        expected = 0

    assert scholarship(value, credit, violation) == expected


# P11: Total score range
@settings(max_examples=500)
@given(
    st.integers(0, 10),
    st.integers(0, 40),
    st.integers(0, 10),
    st.integers(0, 10),
    st.integers(0, 30),
)
def test_total_score_range(att, lab, quiz1, quiz2, exam):
    result = total_score(att, lab, quiz1, quiz2, exam)
    assert 0 <= result <= 100


# P12: Total score oracle
@settings(max_examples=500)
@given(
    st.integers(0, 10),
    st.integers(0, 40),
    st.integers(0, 10),
    st.integers(0, 10),
    st.integers(0, 30),
)
def test_total_score_matches_sum(att, lab, quiz1, quiz2, exam):
    expected = att + lab + quiz1 + quiz2 + exam
    assert total_score(
        att, lab, quiz1, quiz2, exam
    ) == pytest.approx(expected)


# Invalid input strategies
def below_zero():
    return st.integers(min_value=-1000, max_value=-1)


def above_limit(limit):
    return st.integers(
        min_value=limit + 1,
        max_value=limit + 1000
    )


# Generate valid values for all five fields.
@st.composite
def valid_components(draw):
    return {
        "att": draw(st.integers(0, 10)),
        "lab": draw(st.integers(0, 40)),
        "quiz1": draw(st.integers(0, 10)),
        "quiz2": draw(st.integers(0, 10)),
        "exam": draw(st.integers(0, 30)),
    }


def assert_invalid_component(values, field, invalid):
    arguments = dict(values)
    arguments[field] = invalid
    with pytest.raises(ValueError):
        total_score(**arguments)


# P13: Attendance below minimum
@settings(max_examples=300)
@given(valid_components(), below_zero())
def test_att_below_minimum(values, invalid):
    assert_invalid_component(values, "att", invalid)


# P14: Attendance above maximum
@settings(max_examples=300)
@given(valid_components(), above_limit(10))
def test_att_above_maximum(values, invalid):
    assert_invalid_component(values, "att", invalid)


# P15: Lab below minimum
@settings(max_examples=300)
@given(valid_components(), below_zero())
def test_lab_below_minimum(values, invalid):
    assert_invalid_component(values, "lab", invalid)


# P16: Lab above maximum
@pytest.mark.xfail(
    strict=True,
    reason="Known bug: lab=41 is accepted instead of raising ValueError"
)
@settings(max_examples=300)
@example(
    values={
        "att": 0,
        "lab": 0,
        "quiz1": 0,
        "quiz2": 0,
        "exam": 0,
    },
    invalid=41,
)
@given(valid_components(), above_limit(40))
def test_lab_above_maximum(values, invalid):
    assert_invalid_component(values, "lab", invalid)


# P17: Quiz 1 below minimum
@settings(max_examples=300)
@given(valid_components(), below_zero())
def test_quiz1_below_minimum(values, invalid):
    assert_invalid_component(values, "quiz1", invalid)


# P18: Quiz 1 above maximum
@settings(max_examples=300)
@given(valid_components(), above_limit(10))
def test_quiz1_above_maximum(values, invalid):
    assert_invalid_component(values, "quiz1", invalid)


# P19: Quiz 2 below minimum
@settings(max_examples=300)
@given(valid_components(), below_zero())
def test_quiz2_below_minimum(values, invalid):
    assert_invalid_component(values, "quiz2", invalid)


# P20: Quiz 2 above maximum
@settings(max_examples=300)
@given(valid_components(), above_limit(10))
def test_quiz2_above_maximum(values, invalid):
    assert_invalid_component(values, "quiz2", invalid)


# P21: Exam below minimum
@settings(max_examples=300)
@given(valid_components(), below_zero())
def test_exam_below_minimum(values, invalid):
    assert_invalid_component(values, "exam", invalid)


# P22: Exam above maximum
@settings(max_examples=300)
@given(valid_components(), above_limit(30))
def test_exam_above_maximum(values, invalid):
    assert_invalid_component(values, "exam", invalid)


# P23: Empty GPA input
@given(st.lists(scores, max_size=0))
def test_gpa_empty_input(values):
    with pytest.raises(ValueError):
        gpa(values)


# P24: Invalid scholarship GPA
@given(
    st.one_of(
        st.integers(-1000, -1),
        st.integers(5, 1000)
    ),
    credits,
    st.booleans()
)
def test_scholarship_invalid_gpa(value, credit, violation):
    with pytest.raises(ValueError):
        scholarship(value, credit, violation)


# P25: Invalid scholarship credits
@given(gpas, below_zero(), st.booleans())
def test_scholarship_invalid_credits(value, credit, violation):
    with pytest.raises(ValueError):
        scholarship(value, credit, violation)
