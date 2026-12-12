def calculate_total(price, discount=20):
    return price - (price * discount / 100)

if __name__ == "__main__":
    print("Online Store Service Running. Sample Total:", calculate_total(1000, 20))
