# Password-Checker

A simple password checker for the terminal, written in Python.
It tells you how strong your password is and what is missing.
The output is in German.

## Features
- At least 10 characters
- At least 3 digits and 5 letters
- At least 1 uppercase and 1 lowercase letter
- At least 1 special character
- No spaces
- No simple patterns like `abc` or `123`
- Shows everything that is missing
- Shows a security level from very weak to very strong

## How to run
```bash
git clone https://github.com/krausdaniel24-ops/Password-Checker.git
cd Password-Checker
python password_checker.py
```

## Example
```
Geben sie das Passwort ein, welches sie überprüfen möchten.
Password-Eingabe:f
- Zu kurz
- Mind. 3 Zahlen erforderlich
- Mind. 5 Buchstaben erforderlich
- Mind. 1 Groß-Buchstabe erforderlich
- Mind. 1 Sonderzeichen erforderlich
Level: Sehr Schwach!
```

## Note
This is a learning project. Please don't type in your real passwords.