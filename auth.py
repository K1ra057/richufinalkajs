import json
import hashlib


def hash_password(password: str) -> str:
    """Повертає SHA-256 хеш пароля"""
    return hashlib.sha256(password.encode()).hexdigest()


def authorize():
    """Авторизація користувача по імені та паролю"""
    username = input("Введіть ім’я користувача: ")
    password = input("Введіть пароль: ")

    with open("users.json", "r", encoding="utf-8") as f:
        users = json.load(f)

    user = next((u for u in users if u["name"] == username), None)

    if not user:
        raise PermissionError("❌ Користувача не знайдено!")

    if user["password"] != hash_password(password):
        raise PermissionError("❌ Невірний пароль!")

    print(f"✅ Авторизація успішна. Роль: {user['access_right']}")
    return user
