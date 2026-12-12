from app import calculate_total

def test_discount():
    assert calculate_total(1000, 10) == 900
