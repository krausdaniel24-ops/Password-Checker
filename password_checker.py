"""Password Checker that tells you if a password is safe"""


def check(password):
    """Checks the password and prints what is missing."""

    missing = []

    # At least 10 characters
    if len(password) < 10:
        missing.append("Zu kurz")

    # No simple patterns
    if "abc" in password or "123" in password:
        missing.append("Keine offensichtlichen Kombinationen verwenden")
    
    # At least 3 digits
    count1 = 0
    for i in password:
        if i.isdigit():
            count1 = count1 + 1
    if count1 < 3: 
        missing.append("Mind. 3 Zahlen erforderlich")
    
    # At least 5 letters
    count2 = 0
    for i in password:
        if i.isalpha():
            count2 = count2 + 1
    if count2 < 5:
        missing.append("Mind. 5 Buchstaben erforderlich")
    
   # At least 1 uppercase letter
    count3 = 0
    for i in password:
        if i.isupper():
            count3 = count3 + 1
    if count3 < 1:
        missing.append("Mind. 1 Groß-Buchstabe erforderlich")
    
    # At least 1 lowercase letter
    count4 = 0
    for i in password:
        if i.islower():
            count4 = count4 + 1
    if count4 < 1:
        missing.append("Mind. 1 Klein-Buchstabe erforderlich")
    
    # At least 1 special character
    count5 = 0
    for i in password:
        if not i.isalnum():
            count5 = count5 + 1
    if count5 < 1:  
        missing.append("Mind. 1 Sonderzeichen erforderlich")
    
    # No spaces
    for i in password:
        if i == " ":
            missing.append("Leerzeichen verboten")
            break
    
    # Show what is missing
    for i in missing:
        print("-", i)

    # Show the security-level
    if len(missing) == 0:
        print("Level: Sehr Stark!")

    elif len(missing) < 3:
        print("Level: Stark!")

    elif len(missing) <= 4:
        print("Level: Schwach!")

    else:
        print("Level: Sehr Schwach!")

# Ask for the password
password = input("Geben sie das Passwort ein, welches sie überprüfen möchten. \nPassword-Eingabe:")
check(password)
