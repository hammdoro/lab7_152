import pytest
from registration import can_register


def test_total_22():
    assert can_register(18, 4, 3.0, False) is True

def test_total_23():
    assert can_register(19, 4, 3.0, False) is False

def test_advisor_23():
    assert can_register(19, 4, 3.0, True) is True

def test_total_26():
    assert can_register(22, 4, 3.0, True) is False

def test_low_gpa():
    assert can_register(12, 4, 1.99, True) is False