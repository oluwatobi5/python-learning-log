# Password Strength Checker
password = input("Enter your password: ").strip()

# no_of_characters = 0

# for character in password:
#     no_of_characters += 1

is_strong = False

# for character in password:
#     if no_of_characters >= 8 and character.isdigit():
#         is_strong = True



for character in password:
    if len(password) >= 8 and character.isdigit():
        is_strong = True

if is_strong:
    print("Your password is strong.")
else:
    print("Your password is weak.")