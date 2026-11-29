try:
    age_input = input("Enter your age: ").strip()
    age = int(age_input)

    if age <= 0:
        raise ValueError("Age must be a positive whole number.")

    if age % 2 == 0:
        print(f"Your age ({age}) is valid and EVEN.")
    else:
        print(f"Your age ({age}) is valid and ODD.")

except ValueError:
    print("ValueError: Please enter a valid whole number (no decimals, letters, or special characters).")