# Simple USSD menu

code = input("Enter the USSD code: ").strip()

if code == "*123#":
    print("=" * 26)
    print("Welcome! to the USSD menu: ")
    print("1. Check Balance")
    print("2. Buy Data")
    print("3. Borrow Airtime")
    print("=" * 26)
    print()

    print("Enter a choice(1-3):")
    choice = input("> ").strip()
    print()
    balance = 500

    if choice == "1":
        print(f"Your current balance: ₦{balance:.2f}")

    # For data plans
    elif choice == "2":
        print("Data Plans:")
        print("1. ₦350 for 1GB valid for a day")
        print("2. ₦600 for 2.5GB valid for a day")
        print()
        print("Pick a plan(1-2)")
        plan_choice = input("> ").strip()

        if plan_choice == "1" and balance >= 350:
            balance -= 350
            print("You have successfully purchased 1GB")

        elif plan_choice == "2" and balance >= 600:
            balance -= 600
            print("You have successfully purchased 2.5GB")
        else:
            print("You must pick a valid plan and your balance should be greater than the price of the plan.")
        
        print(f"Current Balance: ₦{balance:.2f}")    

    # For borrowing airtime
    elif choice == "3":
        borrowed_airtime = float(input("Enter the amount of airtime you wish to borrow: "))
        print(f"You have successfully borrowed ₦{borrowed_airtime:.2f}")

    else:
        print(f"{choice} is an invalid choice.")
else:
    print(f"{code} is an invalid USSD code.")