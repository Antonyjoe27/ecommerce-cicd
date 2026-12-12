from app import calculate_total, apply_coupon

def test_discount():
    assert calculate_total(1000, 20) == 800

def test_coupon():
    assert apply_coupon(1000, 50) == 950
