import json
import hashlib
import os


def hash_password(password: str) -> str:
    """Повертає SHA-256 хеш пароля"""
    return hashlib.sha256(password.encode()).hexdigest()


def add_user(file_path="users.json"):
    """Додає нового користувача у JSON базу"""
    if not os.path.exists(file_path):
        with open(file_path, "w", encoding="utf-8") as f:
            json.dump([], f, indent=4)

    with open(file_path, "r", encoding="utf-8") as f:
        users = json.load(f)

    # Зчитуємо дані
    name = input("Введіть ім’я користувача: ")
    role = input("Введіть роль (admin/user): ").strip().lower()
    password = input("Введіть пароль: ")

    # Генеруємо id
    new_id = max([u["id"] for u in users], default=0) + 1

    new_user = {
        "id": new_id,
        "name": name,
        "access_right": role,
        "password": hash_password(password)
    }

    users.append(new_user)

    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(users, f, indent=4, ensure_ascii=False)

    print(f"✅ Користувача {name} додано (роль: {role})")


if __name__ == "__main__":
    add_user()
