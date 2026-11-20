# Hostel Budget Splitter
total_cost = float(input("Enter the total grocery cost: "))
roommates = int(input("Enter the number of roomates: "))

cost_per_roomate = total_cost / roommates

print(f"Each roommate should pay: ₦{cost_per_roomate:.2f}")