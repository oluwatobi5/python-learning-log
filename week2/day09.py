# PIN Lockout System

pin = "1234"
is_running = True
attempts = 3

while is_running:


    user_pin = input("Enter the 4-digit PIN: ").strip()
    if pin == user_pin:
        print("Correct!")
        break
    else:
        attempts -= 1
        print("Incorrect PIN!")

    if attempts == 0:
        print(f"Card blocked")
        is_running = False
