"""Password Checker that tells you if a password is safe"""


def check(password):
    """Checks if the password is safe, returns True of False."""

    if len(password) < 10:
        return False

    if "abc" in password or "123" in password:
        return False
    
    



password = input("Geben sie das Passwort ein, welches sie überprüfen möchten. \nPassword-Eingabe:")