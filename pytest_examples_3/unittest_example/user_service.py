def validate_email(email: str) -> bool:
    email = email.strip()

    if email.count("@") != 1:
        return False

    username, domain = email.split("@")

    return bool(username and "." in domain)


def normalize_email(email: str) -> str:
    return email.strip().lower()


def validate_password(password: str) -> bool:
    return len(password) >= 8