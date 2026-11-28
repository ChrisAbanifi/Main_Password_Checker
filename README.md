# Password Strength Checker

## 1. Project Overview

The Password Strength Checker is a Python application designed to evaluate the strength of passwords based on different security criteria.

The application analyses password length, character types, common passwords and predictable character sequences to calculate a strength score.

The project includes two interfaces:
- A Command-Line Interface (CLI).
- A Graphical User Interface (GUI) developed using Python Tkinter.

## 2. Project Features

- Checks password length.
- Identifies uppercase and lowercase letters.
- Detects numbers and special characters.
- Identifies commonly used passwords.
- Detects predictable character sequences such as `abc` and `1234`.
- Calculates a numerical password score.
- Classifies passwords as Weak, Medium or Strong.
- Provides a graphical interface using Tkinter.
- Updates password strength automatically as the user types.
- Allows users to show or hide their passwords.
- Includes a clear button to reset the input.

## 3. Technologies Used

- **Python:** Main programming language.
- **Tkinter:** Used to develop the graphical user interface.
- **Git:** Used for version control.
- **GitHub:** Used to store and manage the project repository.

## 4. Project Structure

```text
Password Checker/
│
├── password_logic.py
├── password_checker.py
├── password_checker_gui.py
└── README.md
```

### File Descriptions

**password_logic.py**

Contains the main password evaluation logic, including:
- COMMON_PASSWORDS
- SEQUENCES
- calculate_score()
- get_strength()

**password_checker.py**

Provides the command-line version of the application. It accepts a password through terminal input and displays the score and strength.

**password_checker_gui.py**

Contains the graphical version of the application. It provides password input, live strength checking, password visibility controls and a clear button.

## 5. Password Scoring System

The application uses a point-based scoring system.

| Criteria | Points |
|---|---:|
| Password has at least 8 characters | +1 |
| Password has at least 12 characters | +1 |
| Contains uppercase letters | +1 |
| Contains lowercase letters | +1 |
| Contains numbers | +1 |
| Contains special characters | +1 |
| Matches a common password entry | -2 |
| Contains an obvious sequence | -1 |

The maximum possible score is 6 before penalties. Penalties can reduce the score below zero.

### Password Strength Classification

| Score | Strength |
|---|---|
| 0–2 | Weak |
| 3–4 | Medium |
| 5–6 | Strong |

## 6. Installation and Requirements

The project requires Python 3 installed on your computer.

Tkinter is included with standard Windows Python installations.

No additional third-party Python packages are required.

## 7. How to Run the Application

### Command-Line Version

Open your terminal in the project folder and run:


Enter a password when prompted. The application will calculate and display its score and strength.

### Graphical User Interface

Run the following command:

The graphical application will open in a separate window.

Enter a password to see its strength update automatically.

## 8. Testing

The application can be tested using different password combinations, including:

- `password`
- `Tr0ub4dor&3`
- `password123`
- `abc12345678XYZ!`

Testing helps verify the scoring calculations, password classification and GUI functionality.

Additional tests include checking the show/hide password feature and the clear button.

## 9. Code Design

The project follows a modular programming approach.

The password evaluation functions are stored separately in `password_logic.py` and imported into both the command-line and graphical applications.

This reduces code duplication, improves maintainability and allows the same password evaluation rules to be reused across different interfaces.

The application also uses a main guard (`if __name__ == "__main__":`) to prevent the main program from executing automatically when its modules are imported.

## 10. Limitations

- The application uses a basic point-based scoring method.
- Its common-password list contains only a small selection of passwords.
- It does not check passwords against external databases or leaked-password services.
- A high score does not guarantee that a password is completely secure.

## 11. Future Improvements

Possible future improvements include:
- Expanding the common-password database.
- Adding automated unit tests.
- Improving the graphical interface design.
- Adding a password generator.
- Introducing more advanced password security checks.

## 12. Author

**Project:** Password Strength Checker  
**Language:** Python  
**Interface:** Command-Line and Graphical User Interface
