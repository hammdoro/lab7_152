def shipping_fee(weight):
    if weight <= 0 or weight > 30:
        raise ValueError
    if weight <= 2:
        return 50
    if weight <= 10:
        return 100
    return 200