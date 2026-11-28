Password Strength Checker

Introduction

I have created a password strength checker programme, with Python. The programme assesses the strength of a password. An important goal for this project was to help people recognise the benefits of strong passwords and to highlight poor password practice.

Whilst passwords are an essential element of online security, many people use weak, and/or easily guessed passwords. These can then become vulnerable to unauthorised access.

By assessing various aspects of a password, my programme assigns a password a score dependent on how secure it is.

My password strength checker can be accessed via both a Command Line Interface (CLI) and Graphical User Interface (GUI). Both interfaces utilise the same password assessment functionality.

Project Objectives

To create a password strength checker.

To assess a password by assessing its length and composition.

To recognise commonly used passwords and obvious patterns.

To assign a score to a password.

To categorise passwords as Weak, Medium or Strong.

To create a GUI to facilitate programme usage.

To implement and exhibit good programming practice including modularity.

To test my programme using varying passwords.

Technologies

Python was my primary programming language. Python has in-built functionality for assessing character type, manipulating strings and performing mathematical operations.

Tkinter is a recognised Python library which I utilised to construct my GUI. It has a range of widgets including buttons, labels, tick boxes and a password entry box.

Git was implemented for version control so that I could monitor and manage alterations to my programme.

GitHub was then used to provide remote storage for my code. This made management, and sharing of my source code simpler.

Visual Studio Code was my integrated development environment. It was used to write, edit and execute Python code and to debug.

Project Structure

My programme comprises of three Python files.

```text

Password Checker/

│

├── password_logic.py

├── password_checker.py

├── password_checker_gui.py

└── README.md

```

password_logic.py

This file holds the core of my programme’s password assessment functionality. It contains a constant list of common passwords and common patterns. Two key functions included within this file are calculate_score() and get_strength().

The calculate_score() function assesses a password and assigns it a score. The get_strength() function analyses this score to decide if a password is Weak, Medium or Strong.

password_checker.py

This file facilitates the CLI interface. It involves prompting the user for a password. It then accesses the password assessment functions in password_logic.py and outputs the password score and strength to the terminal.

password_checker_gui.py

This file was created using Tkinter and implements the GUI interface. Users are able to type in a password and instantly obtain feedback regarding its strength.

Password Assessment and Scoring

My programme assigns my password assessment system a scoring mechanism. Before applying any deductions, a maximum score of 6 can be attained.

Password scoring is as follows:

Password criterion Awarded points

Password is 8 or more characters long +1

Password is 12 or more characters long +1

Password has upper-case characters +1

Password has lower-case characters +1

Password has numerical values +1

Password has special characters +1

Password is a common password -2

Password has an obvious pattern -1

Each criterion is analysed and assessed in isolation. For instance, if a password has upper-case, lower-case, numerical and special characters in it then it will gain a point for each of these.

Furthermore, extra points can be gained for long passwords. Passwords which are 12 characters or longer can achieve two of these points.

Common Password Recognition

Within my programme I have included a list of common passwords such as:

password

123456

12345678

qwerty

admin

Should a password include one of these then my programme will apply a 2 point deduction.

This is intended to dissuade people from using easily guessed passwords, despite these passwords also possibly comprising of varied character types.

Pattern Recognition

My programme also recognises common password patterns such as: abc, 1234, abcd and qwerty.

Whereas a password includes one, or more, of these patterns, my programme will apply a 1 point deduction. Only one point will be taken off, irrespective of how many patterns are identified in a password.

Password Strength Categorisation

Following password scoring, my programme categorises a password as Weak, Medium or Strong.

Score Category

0-2 Weak

3-4 Medium

5-6 Strong

Negative scores are also deemed Weak.

Typically, Weak passwords lack sufficient length and/or exhibit easily guessable features. Medium passwords partially conform to password assessment criteria and so can be further strengthened. On the other hand, Strong passwords largely, if not completely, satisfy password assessment criteria and are not heavily penalised.

It should be noted that my password categorisations are based upon my scoring system and do not formally certify a password’s security.

Graphical User Interface

Python’s Tkinter was used to construct my GUI and thus facilitate programme usage.

My GUI includes:

Password Entry Box – for password input.

Show Password Tick Box – to enable or disable password visibility.

Password Check Button – to manually initiate password assessment.

Password Score – to display a password’s numerical score.

Password Strength – to show a password’s category. Weak passwords are shown in red, Medium passwords in orange and Strong passwords in green.

Clear Button – to clear password and result information.

Furthermore, my GUI also employs a StringVar and trace_add() functionality. This enables my programme to automatically re-analyse and re-categorise a password as a person inputs or deletes characters.

Modularity and Code Re-usability

My programme was designed so that my password assessment functionality was separated from my interfaces.

Rather than duplicating password assessment functions in different files, my programme utilises one central module known as password_logic.py.

Both my CLI and GUI then access the functions in this file.

```python

from password_logic import calculate_score, get_strength

```

This method helps to avoid code replication and enhances programme manageability. Should my password assessment criteria require amendment, I would simply modify my password_logic.py file.

My programme has also implemented Python’s main guard:

```python

if __name__ == "__main__":

```

This ensures that my programme’s main is not automatically executed when my programme’s functions are imported into another Python file.

Testing and Evaluation

It is crucial that I test my programme so that my password assessment functionality is functioning appropriately and that my GUI behaves as intended.

Below is a selection of test passwords together with their anticipated scores:

Test password Anticipated score Password category

password 0 Weak

Tr0ub4dor&3 5 Strong

password123 1 Weak

abc12345678XYZ! 3 Medium

In addition, my GUI should be tested to ensure that the password strength is instantly and accurately updated as characters are added to or deleted from a password.

Manual testing can also be undertaken to ensure that my Show Password tick box successfully enables and disables password visibility and that my Clear button effectively clears both password and result information.

As my CLI and GUI access identical password assessment functions, they should both assign the same score to a given password.

Limitations

Whilst my programme does offer basic password assessment functionality, there are areas that could be enhanced.

Primarily, my list of common passwords is not extensive and does not fully encompass all frequently used passwords. My scoring system is also relatively basic and does not assess how long it might take to guess a password.

Moreover, my programme does not interface with external password databases and so cannot investigate whether or not a password has been involved in a previous data leak.

Consequently, my password category information should be considered as instructive rather than as a definitive indicator of a password’s security.

Conclusion

This project has illustrated how Python can be used to construct an applicable programme. It has integrated password assessment, modularity, GUI creation and version control. By isolating my password assessment functionality from my interfaces, I have been able to both better structure my programme and re-use my code.

Creating both a CLI and GUI has also highlighted my capacity to establish differing interfaces based upon a common programming foundation.

In summary, I have therefore obtained hands-on experience of Python programming, problem solving, testing and programme creation.
