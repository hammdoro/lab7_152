import pytest
from shipping import shipping_fee

def test_1kg():
    assert shipping_fee(1) == 50

def test_5kg():
    assert shipping_fee(5) == 100

def test_20kg():
    assert shipping_fee(20) == 200

def test_0kg():
    with pytest.raises(ValueError):
        shipping_fee(0)

def test_31kg():
    with pytest.raises(ValueError):
        shipping_fee(31)

def test_edges():
    assert shipping_fee(2) == 50
    assert shipping_fee(10) == 100
    assert shipping_fee(30) == 200
