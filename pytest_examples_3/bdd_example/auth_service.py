def login(email: str, password: str) -> bool:
    print(f"Login attempt: {email}")

    return (
        email == "user@example.com"
        and password == "Password123"
    )