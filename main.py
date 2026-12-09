
# Function 1 - Check password requirements
def check_requirements(password):
    length = len(password)
    uppercase = any(char.isupper() for char in password)
    lowercase = any(char.islower() for char in password)
    num = any(char.isdigit() for char in password)
    special = any(not char.isalnum() and not char.isspace()
                  for char in password)

    return length, uppercase, lowercase, num, special


# Function 2 - Calculate score
def calculate_score(length, uppercase, lowercase, num, special):
    score = 0

    if length >= 15:
        score += 1

    if uppercase:
        score += 1

    if lowercase:
        score += 1

    if num:
        score += 1

    if special:
        score += 1

    return score


# Function 3 - Check password strength
def check_strength(length, score):
    if length < 15 or score <= 2:
        return "Weak Password"

    elif score == 3:
        return "Medium Password"

    elif score == 4:
        return "Strong Password"

    else:
        return "Very Strong Password"


# Main program
print("Password Checker")
print("Password should be at least 8 characters")

password = input("Enter a password: ")

while len(password) < 8:
    print("Your password is too weak")
    password = input("Enter a password: ")


# Call function 1
length, uppercase, lowercase, num, special = check_requirements(password)


# Display requirements
print(f"Password length: {length}")
print(f"Uppercase letters: {uppercase}")
print(f"Lowercase letters: {lowercase}")
print(f"Numbers: {num}")
print(f"Special characters: {special}")


# Call function 2
score = calculate_score(length, uppercase, lowercase, num, special)

print(f"Your score is {score}/5")


# Call function 3
strength = check_strength(length, score)

print(strength)


