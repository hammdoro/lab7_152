from shipping import shipping_fee

def test_1kg():
    assert shipping_fee(1) == 50