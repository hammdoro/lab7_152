import pytest
from registration import can_register


def test_total_22():
    assert can_register(18, 4, 3.0, False) is True