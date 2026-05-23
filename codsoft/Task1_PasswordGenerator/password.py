import random
import string

print("PASSWORD GENERATOR")

try:
    length = int(input("Enter password length (min 4): "))

    if length < 4:
        print("Error: Minimum length is 4")
        exit()

    print("\nOptions (y/n):")
    use_upper = input("Include uppercase letters? ").lower() == "y"
    use_digits = input("Include digits? ").lower() == "y"
    use_symbols = input("Include symbols? ").lower() == "y"

    lower = string.ascii_lowercase
    upper = string.ascii_uppercase if use_upper else ""
    digits = string.digits if use_digits else ""
    symbols = string.punctuation if use_symbols else ""

    all_chars = lower + upper + digits + symbols

    if not all_chars:
        print("Error: No character types selected!")
        exit()

    password = []

    # Ensure at least one lower case always
    password.append(random.choice(lower))

    if use_upper:
        password.append(random.choice(upper))
    if use_digits:
        password.append(random.choice(digits))
    if use_symbols:
        password.append(random.choice(symbols))

    for _ in range(length - len(password)):
        password.append(random.choice(all_chars))

    random.shuffle(password)

    final_password = "".join(password)

    print("\nGENERATED PASSWORD:", final_password)

except ValueError:
    print("Error: Please enter a valid number")