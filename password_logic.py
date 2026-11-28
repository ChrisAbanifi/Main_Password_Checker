COMMON_PASSWORDS = [
    "password",
    "123456",
    "12345678",
    "qwerty",
    "admin"
]

SEQUENCES = ["abc", "1234", "abcd", "qwerty"]


def calculate_score(password):
    score = 0

    if len(password) >= 8:
        score += 1

    if len(password) >= 12:
        score += 1

    if any(char.isupper() for char in password):
        score += 1

    if any(char.islower() for char in password):
        score += 1

    if any(char.isdigit() for char in password):
        score += 1

    if any(not char.isalnum() for char in password):
        score += 1

    if any(word in password.lower()
           for word in COMMON_PASSWORDS):
        score -= 2

    if any(sequence in password.lower()
           for sequence in SEQUENCES):
        score -= 1

    return score


def get_strength(score):
    if score <= 2:
        return "Weak"
    elif score <= 4:
        return "Medium"
    else:
        return "Strong"
