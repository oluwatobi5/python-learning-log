# Tax Helper

def calculate_discount(price, percent):
    discount = price * (percent/100)
    discounted_price = price - discount
    print(f"Original Price: {price:.2f}")
    print(f"Discount Percentage: {percent:.2f}%" )
    print(f"Discounted Price: {discounted_price:.2f}\n")

calculate_discount(5000, 10)
calculate_discount(10000, 15)
calculate_discount(7000, 5)

