def calculate_total(price, discount=20):
    return price - (price * discount / 100)

def apply_coupon(price, coupon_amount=50):
    return max(0, price - coupon_amount)

if __name__ == "__main__":
    print("Online Store Service Running. Sample Total:", calculate_total(1000, 20))
    print("After Coupon:", apply_coupon(1000, 50))
