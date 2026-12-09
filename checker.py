from pathlib import Path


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

def check_common_password(password):

    file_path = Path(__file__).parent / "common_passwords.txt"

    with open(file_path, "r", encoding="utf-8") as file:
        common_passwords = file.read().splitlines()

    if password.lower() in common_passwords:
        return True

    else:
        return False
