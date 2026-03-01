import string
import random

# Check password strength
def check_password_strength(password):
    score = 0
    suggestions = []

    # Length check
    if len(password) >= 8:
        score += 1
    else:
        suggestions.append("Use at least 8 characters.")

    # Uppercase check
    if any(char.isupper() for char in password):
        score += 1
    else:
        suggestions.append("Add uppercase letters.")

    # Lowercase check
    if any(char.islower() for char in password):
        score += 1
    else:
        suggestions.append("Add lowercase letters.")

    # Digit check
    if any(char.isdigit() for char in password):
        score += 1
    else:
        suggestions.append("Add numbers.")

    # Special character check
    if any(char in string.punctuation for char in password):
        score += 1
    else:
        suggestions.append("Add special characters (!@#$ etc).")

    # Strength rating
    if score <= 2:
        strength = "Weak"
    elif score == 3 or score == 4:
        strength = "Medium"
    else:
        strength = "Strong"

    return strength, suggestions


# Generate secure password
def generate_password(length=12):
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(characters) for _ in range(length))
    return password


def main():
    while True:
        print("\n--- Password Security Tool ---")
        print("1. Check Password Strength")
        print("2. Generate Secure Password")
        print("3. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            user_password = input("Enter password to check: ")
            strength, suggestions = check_password_strength(user_password)

            print(f"\nPassword Strength: {strength}")

            if suggestions:
                print("Suggestions to improve:")
                for suggestion in suggestions:
                    print("-", suggestion)

        elif choice == "2":
            length = int(input("Enter desired password length (minimum 8): "))
            if length < 8:
                print("Length must be at least 8.")
            else:
                secure_password = generate_password(length)
                print("\nGenerated Secure Password:")
                print(secure_password)

        elif choice == "3":
            print("Goodbye 👋")
            break

        else:
            print("Invalid option. Try again.")


if __name__ == "__main__":
    main()