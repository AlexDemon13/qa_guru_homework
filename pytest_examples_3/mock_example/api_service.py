import requests


def get_user(user_id: int) -> dict:
    response = requests.get(
        f"https://jsonplaceholder.typicode.com/users/{user_id}",
        timeout=5
    )

    response.raise_for_status()

    return response.json()


def get_user_name(user_id: int) -> str:
    user = get_user(user_id)

    return user["name"]