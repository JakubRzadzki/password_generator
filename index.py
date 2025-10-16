import re
import secrets
import string


def generate_password(length=16, nums=1, special_chars=1, uppercase=1, lowercase=1):

    letters = string.ascii_letters
    digits = string.digits
    symbols = string.punctuation

    all_characters = letters + digits + symbols

    while True:
        password = ''
        for _ in range(length):
            password += secrets.choice(all_characters)
        
        constraints = [
            (nums, r'\d'),
            (special_chars, fr'[{symbols}]'),
            (uppercase, r'[A-Z]'),
            (lowercase, r'[a-z]')
        ]

        if all(
            constraint <= len(re.findall(pattern, password))
            for constraint, pattern in constraints
        ):
            break
    
    return password
    
    
if __name__ == '__main__':
    print("=== Secure Password Generator ===")

    while True:
        try:
            how_long = int(input("How long should your password be? "))
            if how_long < 1:
                print(" Password length must be greater than 0!")
                continue
            break
        except ValueError:
            print(" Please enter a whole number!")

    while True:
        try:
            is_uppercase_allowed = int(input("Do you want uppercase letters? (1 = Yes, 0 = No): "))
            if is_uppercase_allowed in (0, 1):
                break
            else:
                print(" Please enter 1 or 0")
        except ValueError:
            print(" Please enter a whole number!")

    while True:
        try:
            is_lowercase_allowed = int(input("Do you want lowercase letters? (1 = Yes, 0 = No): "))
            if is_lowercase_allowed in (0, 1):
                break
            else:
                print(" Please enter 1 or 0")
        except ValueError:
            print(" Please enter a whole number!")

    while True:
        try:
            is_special_chars_allowed = int(input("Do you want special characters? (1 = Yes, 0 = No): "))
            if is_special_chars_allowed in (0, 1):
                break
            else:
                print(" Please enter 1 or 0")
        except ValueError:
            print(" Please enter a whole number!")

    new_password = generate_password(
        length=how_long,
        special_chars=is_special_chars_allowed,
        uppercase=is_uppercase_allowed,
        lowercase=is_lowercase_allowed
    )

    print(f'Your new password is: {new_password}')
