# Airtime & Data Calculator
amount = float(input("Enter amount in naira: "))
data_plans = int(amount) // 500
change = amount % 500
print()
print(f"Number of ₦500 data plans you can buy: {data_plans}")
print(f"Change left after purchase: ₦{change:.2f}")