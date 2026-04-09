# Password Strength Checker


def load_common_passwords(filename):
    file = open(filename, "r")
    passwords = file.read().splitlines()
    file.close()
    return passwords


def check_character_variety(password):
    has_lower = False
    has_upper = False
    has_digit = False
    has_special = False

    for char in password:
        if char.islower():
            has_lower = True
        elif char.isupper():
            has_upper = True
        elif char.isdigit():
            has_digit = True
        else:
            has_special = True

    return has_lower, has_upper, has_digit, has_special


def get_tip(is_common, length, has_lower,
            has_upper, has_digit, has_special):
    if is_common:
        return (
            "Your password is on a list of common passwords."
            " Pick something more unique!"
        )
    elif length < 8:
        return "Make your password at least 8 characters long."
    elif not has_upper:
        return "Add some uppercase letters."
    elif not has_lower:
        return "Add some lowercase letters."
    elif not has_digit:
        return "Throw in some numbers."
    elif not has_special:
        return "Add a special character like ! @ # $ %"
    elif length < 12:
        return (
            "Try making it 12+ characters for extra security."
        )
    else:
        return "Nice work! Your password is solid."


def check_password(password, common_passwords):
    score = 0
    length = len(password)

    # Length score
    if length >= 12:
        score += 3
    elif length >= 8:
        score += 2
    else:
        score += 1

    # Character variety score
    has_lower, has_upper, has_digit, has_special = (
        check_character_variety(password)
    )

    if has_lower:
        score += 1
    if has_upper:
        score += 1
    if has_digit:
        score += 1
    if has_special:
        score += 1

    # Overrides
    is_common = password.lower() in common_passwords
    if is_common:
        score = 1
    elif length < 5:
        score = 1

    # Rating
    if score <= 3:
        rating = "WEAK"
    elif score <= 5:
        rating = "MEDIUM"
    else:
        rating = "STRONG"

    # Tip
    tip = get_tip(
        is_common, length, has_lower,
        has_upper, has_digit, has_special
    )

    return rating, score, tip


# Main program
common_passwords = load_common_passwords("common_passwords.txt")
password = input("Enter a password: ")
rating, score, tip = check_password(password, common_passwords)

print("Password strength:", rating)
print("Score:", score, "out of 7")
print("Tip:", tip)
