#  This file was automatically generated using Pynguin.

import pytest
import sys
import calc

calc_ = sys.modules["calc"]


def test_0():
    var_1 = calc_.gpa(scores=(69.02,))
    assert var_1 == pytest.approx(1.0, abs=0.01, rel=0.01)


def test_1():
    var_1 = calc_.gpa(scores={False})
    assert var_1 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_48 = calc_.scholarship(gpa_val=var_1, credits=var_1, has_violation=var_1)
    assert var_48 == 0
    with pytest.raises(ValueError):
        calc_.letter_grade(score=-1381)


def test_2():
    var_1 = calc_.gpa(scores={False})
    assert var_1 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_66 = calc_.total_score(
        att=var_1, lab=var_1, quiz1=var_1, quiz2=var_1, exam=var_1
    )
    assert var_66 == pytest.approx(0.0, abs=0.01, rel=0.01)


def test_3():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"[@\x11\xfb")


def test_4():
    var_1 = 2859
    var_62 = complex
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_1,
            lab=191,
            quiz1=complex(-5436.008703, 2265.0),
            quiz2=var_62,
            exam=var_1,
        )


def test_5():
    var_15 = calc_.gpa(scores={10})
    assert var_15 == pytest.approx(0.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.gpa(scores=None)


def test_6():
    var_1 = calc_.gpa(scores={False})
    assert var_1 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_48 = calc_.scholarship(gpa_val=var_1, credits=var_1, has_violation=var_1)
    assert var_48 == 0


def test_7():
    var_1 = calc_.gpa(scores={False})
    assert var_1 == pytest.approx(0.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"W\xdb")


def test_8():
    var_1 = calc_.gpa(scores=b"O")
    assert var_1 == pytest.approx(2.0, abs=0.01, rel=0.01)
    var_109 = calc_.total_score(att=var_1, lab=var_1, quiz1=var_1, quiz2=True, exam=3)
    assert var_109 == pytest.approx(10.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.scholarship(
            gpa_val=var_109, credits=var_1, has_violation=b"\xc1\xcdKrxF-\xd1P\x8aWg 5"
        )


def test_9():
    var_1 = calc_.gpa(scores=(69.02,))
    assert var_1 == pytest.approx(1.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=-1, credits=None, has_violation=var_1)


def test_10():
    var_1 = calc_.gpa(scores={False})
    assert var_1 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_48 = calc_.scholarship(
        gpa_val=var_1, credits=var_1, has_violation=complex(2696.0, 730.157994)
    )
    assert var_48 == 0


def test_11():
    var_63 = hash
    with pytest.raises(ValueError):
        calc_.total_score(
            att=-2489,
            lab="#8;/ESvqxVr~",
            quiz1=var_63,
            quiz2=[False, 336, True],
            exam=complex(2228.396, -2403.5592385),
        )


def test_12():
    var_1 = calc_.gpa(scores={False})
    assert var_1 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_62 = dict
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_1,
            lab=191,
            quiz1=complex(-5436.008703, 2265.0),
            quiz2=var_62,
            exam=var_1,
        )


def test_13():
    var_1 = calc_.gpa(scores={False})
    assert var_1 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_48 = calc_.scholarship(
        gpa_val=var_1, credits=var_1, has_violation=complex(2696.0, 730.157994)
    )
    assert var_48 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_1, lab=-1553.98, quiz1=-895, quiz2=None, exam=-1780)


def test_14():
    var_1 = calc_.gpa(scores={False})
    assert var_1 == pytest.approx(0.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=var_1, credits=-1059.11, has_violation=int)


def test_15():
    var_1 = calc_.gpa(scores=(69.02,))
    assert var_1 == pytest.approx(1.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(att=var_1, lab=var_1, quiz1=True, quiz2=-1316.83, exam=var_1)


def test_16():
    var_1 = calc_.gpa(scores=b"O")
    assert var_1 == pytest.approx(2.0, abs=0.01, rel=0.01)
    var_69 = calc_.total_score(
        att=var_1, lab=False, quiz1=var_1, quiz2=var_1, exam=var_1
    )
    assert var_69 == pytest.approx(8.0, abs=0.01, rel=0.01)


def test_17():
    var_1 = calc_.gpa(scores=(69.02,))
    assert var_1 == pytest.approx(1.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_1,
            lab=var_1,
            quiz1=var_1,
            quiz2=153.53,
            exam={"lgwpb5ZtD\n3b@q_;\r`Q", 346.55, False},
        )


def test_18():
    var_1 = calc_.gpa(scores={False})
    assert var_1 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_72 = calc_.scholarship(gpa_val=var_1, credits=var_1, has_violation=var_1)
    assert var_72 == 0
    var_74 = calc_.scholarship(gpa_val=4.0, credits=var_72, has_violation=var_72)
    assert var_74 == 50


def test_19():
    var_1 = calc_.gpa(scores=(69.02,))
    assert var_1 == pytest.approx(1.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_1,
            lab=var_1,
            quiz1=-2887.22,
            quiz2=b"\x15\x97E\xf5\xd3b\xb1\xaf",
            exam=var_1,
        )


def test_20():
    var_1 = calc_.gpa(scores=b"O")
    assert var_1 == pytest.approx(2.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(att=False, lab=var_1, quiz1=var_1, quiz2=var_1, exam=-2024)


def test_21():
    var_1 = calc_.gpa(scores=b"O")
    assert var_1 == pytest.approx(2.0, abs=0.01, rel=0.01)
    var_69 = calc_.total_score(
        att=var_1, lab=False, quiz1=var_1, quiz2=var_1, exam=var_1
    )
    assert var_69 == pytest.approx(8.0, abs=0.01, rel=0.01)
    var_91 = calc_.total_score(
        att=var_1, lab=var_69, quiz1=var_69, quiz2=var_1, exam=var_1
    )
    assert var_91 == pytest.approx(22.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(att=var_1, lab=30, quiz1=709.0, quiz2=2848.68, exam=var_91)


def test_22():
    var_1 = calc_.gpa(scores=b"O")
    assert var_1 == pytest.approx(2.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(att=var_1, lab=var_1, quiz1=var_1, quiz2=var_1, exam=1163)
