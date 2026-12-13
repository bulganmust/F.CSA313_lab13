#  This file was automatically generated using Pynguin.

import sys
import booking_ai

booking_ai_ = sys.modules["booking_ai"]


def test_0():
    var_0 = booking_ai_.request_allowed(
        request_type="tC0>f",
        trip_status="\n=X\x0c0tT(#ev\\q$wGo",
        route_matched=True,
        available_seats=0,
        passenger_count=-1219,
        available_weight=969,
    )
    assert var_0 is False


def test_1():
    var_0 = booking_ai_.request_allowed(
        request_type=[416, ",\rJR:q:X2c*A", False],
        trip_status=[True, 1804.8, False],
        route_matched=complex(-3030.02, 335.0),
        passenger_count={},
        cargo_weight={-1, -1072, -768.6},
    )
    assert var_0 is False


def test_2():
    var_0 = booking_ai_.request_allowed(
        request_type='CAeGO-PASSENGER-CARGO-PoASSEN3ERO8W5Nt\nmOuMp]! sEQO2]yk} O!$d`"C5d\x0bVrz1',
        trip_status="OPEN",
        route_matched=False,
        available_weight=2,
    )
    assert var_0 is False


def test_3():
    var_54 = True
    var_106 = "PASSENGER"
    var_110 = "OPEN"
    var_111 = True
    var_112 = booking_ai_.request_allowed(
        request_type=var_106,
        trip_status=var_110,
        route_matched=var_111,
        cargo_weight=var_110,
    )
    assert var_112 is False
    var_113 = booking_ai_.request_allowed(
        request_type=False, trip_status=var_54, route_matched=var_54
    )
    assert var_113 is False
    var_114 = booking_ai_.request_allowed(
        request_type=var_113,
        trip_status=var_110,
        route_matched=var_54,
        available_seats=var_112,
    )
    assert var_114 is False


def test_4():
    var_54 = True
    var_128 = "OPEN"
    var_130 = booking_ai_.request_allowed(
        request_type="CARGO",
        trip_status=var_128,
        route_matched=var_54,
        available_seats=1,
    )
    assert var_130 is False


def test_5():
    var_76 = "PASSENGER"
    var_77 = "OPEN"
    var_88 = booking_ai_.request_allowed(
        request_type=var_76,
        trip_status=var_77,
        route_matched=(True, "LZx#wu", "l1G*!?UGI\t~\\T|"),
    )
    assert var_88 is False


def test_6():
    var_54 = True
    var_94 = "PASSENGER"
    var_95 = "OPEN"
    var_96 = booking_ai_.request_allowed(
        request_type=var_94, trip_status=var_95, route_matched=var_54
    )
    assert var_96 is False


def test_7():
    var_54 = True
    var_93 = "PASSENGER"
    var_94 = "OPEN"
    var_97 = 1065
    var_98 = booking_ai_.request_allowed
    var_99 = booking_ai_.request_allowed(
        request_type=var_93,
        trip_status=None,
        route_matched=var_54,
        available_seats=var_97,
        passenger_count=var_98,
        cargo_weight=var_93,
    )
    assert var_99 is False
    var_100 = True
    var_101 = hash
    var_102 = booking_ai_.request_allowed(
        request_type=var_93,
        trip_status=var_94,
        route_matched=var_100,
        passenger_count=var_101,
    )
    assert var_102 is False


def test_8():
    var_106 = "PASSENGER"
    var_107 = "OPEN"
    var_108 = True
    var_109 = booking_ai_.request_allowed(
        request_type=var_106,
        trip_status=var_107,
        route_matched=var_108,
        cargo_weight=var_107,
    )
    assert var_109 is False


def test_9():
    var_54 = True
    var_103 = "PASSENGER"
    var_104 = "OPEN"
    var_105 = booking_ai_.request_allowed(
        request_type=var_103,
        trip_status=var_104,
        route_matched=var_54,
        available_seats=var_54,
        passenger_count=var_54,
        available_weight=var_104,
        cargo_weight=var_104,
    )
    assert var_105 is False
    var_106 = "c(8"
    var_107 = False
    var_108 = booking_ai_.request_allowed(
        request_type=var_106,
        trip_status=var_106,
        route_matched=var_107,
        available_seats=var_54,
    )
    assert var_108 is False


def test_10():
    var_54 = True
    var_106 = "PASSENGER"
    var_107 = "OPEN"
    var_111 = booking_ai_.request_allowed(
        request_type=var_106,
        trip_status=var_107,
        route_matched=var_54,
        cargo_weight=var_106,
    )
    assert var_111 is False
    var_112 = -2905
    var_113 = booking_ai_.request_allowed(
        request_type=var_106,
        trip_status=var_107,
        route_matched=var_54,
        passenger_count=var_112,
    )
    assert var_113 is False


def test_11():
    var_112 = "OPEN"
    var_118 = -2905
    var_119 = "CARGO"
    var_123 = tuple
    var_120 = booking_ai_.request_allowed(
        request_type=None,
        trip_status=var_123,
        route_matched={"J6>\x0c": 1460, "OOEN": 1082.24},
    )
    assert var_120 is False
    var_124 = booking_ai_.request_allowed(
        request_type=var_119,
        trip_status=var_112,
        route_matched=True,
        available_seats=var_118,
        passenger_count=-2904,
        cargo_weight=complex(-1553.907969, -820.0),
    )
    assert var_124 is False
    var_125 = False
    booking_ai_.request_allowed(
        request_type=var_119, trip_status=var_119, route_matched=var_125
    )
    booking_ai_.request_allowed(
        request_type=var_120,
        trip_status=var_119,
        route_matched=var_123,
        available_seats=var_123,
        available_weight=(240.32,),
    )
    var_128 = "zgp{Ao6y"
    var_129 = True
    var_130 = -30
    booking_ai_.request_allowed(
        request_type=-1229.77,
        trip_status=var_128,
        route_matched=var_129,
        passenger_count=var_130,
    )


def test_12():
    var_54 = True
    var_146 = "PASSENGER"
    var_151 = "OPEN"
    var_152 = booking_ai_.request_allowed(
        request_type=var_146,
        trip_status=var_151,
        route_matched=var_54,
        available_weight=False,
    )
    assert var_152 is False


def test_13():
    var_54 = True
    var_109 = "PASSENGER"
    var_112 = "OPEN"
    var_113 = booking_ai_.request_allowed(
        request_type="DPCoFZ1f(!t",
        trip_status="PASSENGER Validate a passenger or cargo request for an intercity trip.\n\n    A request is allowed only when the trip is OPEN, the route\n    matches, and the requested capacity is valid and available.\n\n    Args:\n        request_type: PASSENGER or CARGO.\n        trip_status: Current status of the trip.\n        route_matched: Whether the requested route matches.\n        available_seats: Number of remaining passenger seats.\n        passenger_count: Number of passengers requesting a ride.\n        available_weight: Remaining cargo capacity in kilograms.\n        cargo_weight: Requested cargo weight in kilograms.\n\n    Returns:\n        True if the request satisfies all validation rules.\n        False if any input or business condition is invalid.\n     OQENg_j8j>",
        route_matched=var_54,
    )
    assert var_113 is False
    var_117 = booking_ai_.request_allowed(
        request_type=var_109,
        trip_status=var_112,
        route_matched=var_54,
        cargo_weight=var_109,
    )
    assert var_117 is False
    var_118 = 165
    var_119 = booking_ai_.request_allowed(
        request_type=var_109,
        trip_status=var_112,
        route_matched=var_54,
        passenger_count=var_118,
    )
    assert var_119 is False
