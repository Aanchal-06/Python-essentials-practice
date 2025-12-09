while True:
    password = input("Enter a password (or type 'stop' to end): ")
    if password.lower() == "stop":
        break

    if (len(password) >= 8 and
        any(c.islower() for c in password) and
        any(c.isupper() for c in password) and
        any(c.isdigit() for c in password)):
        print("Password is strong.\n")
    else:
        print("Password is weak.\n")
