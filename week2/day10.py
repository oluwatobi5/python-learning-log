# Multiplication Table Generator

num = int(input("Enter the number which you want to generate it's multiplication table: "))

for i in range(1, 13):
    result = num * i
    print(f"{num} x {i} = {result}")