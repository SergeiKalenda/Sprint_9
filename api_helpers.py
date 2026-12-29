import requests

BACKEND = "https://foodgram-backend-1.foodgram.education-services.ru"


def register_user(user):
    payload = {
        "username": user["username"],
        "email": user["email"],
        "password": user["password"],
        "first_name": user["first_name"],
        "last_name": user["last_name"],
    }
    response = requests.post(f"{BACKEND}/api/users/", json=payload, timeout=30)
    response.raise_for_status()
    return response
