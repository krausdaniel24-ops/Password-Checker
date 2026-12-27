"""Password Checker that tells you if a password is safe"""


def check(password):
    """Checks if the password is safe, returns True of False."""

    # Length Check
    if len(password) < 10:
        return False
    # 'abc' or '123' Check
    if "abc" in password or "123" in password:
        return False
    
    # Min. 3 Int in the password
    count1 = 0
    for i in password:
        if i.isdigit():
            count1 = count1 + 1
    if count1 < 3: 
        return False
    
    # Min. 5 String in the password
    count2 = 0
    for i in password:
        if i.isalpha():
            count2 = count2 + 1
    if count2 < 5:
        return False
    
    # Min. 1 big string
    count3 = 0
    for i in password:
        if i.isupper():
            count3 = count3 + 1
    if count3 < 1:
        return False
    
    # Min. 1 small string
    count4 = 0
    for i in password:
        if i.islower():
            count4 = count4 + 1
    if count4 < 1:
        return False
    
    # Min. 1 (Sonderzeichen)
    count5 = 0
    for i in password:
        if not i.isalnum():
            count5 = count5 + 1
    if count5 < 1:  
        return False
    
    # No (Leerzeichen)
    for i in password:
        if i == " ":
            return False
    

    return True

password = input("Geben sie das Passwort ein, welches sie überprüfen möchten. \nPassword-Eingabe:")

# A print for the user
if check(password):
    print("Ihr Passwort ist sicher!")

else:
    print("Ihr Passwort ist nicht sicher genug!")