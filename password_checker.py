
from password_logic import calculate_score, get_strength


if __name__ == "__main__":

    password = input("Enter your password: ")

    score = calculate_score(password)
    strength = get_strength(score)

    print("\nPassword Score:", score)
    print("Password Strength:", strength)
