import time
import functools
import json
from hashlib import sha256

# Глобальна змінна для зберігання поточного користувача
current_user = None


def load_users():
    """Завантаження користувачів з JSON файлу"""
    try:
        with open('users.json', 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        print("Файл users.json не знайдено")
        return []


def logging_before(func):
    """Декоратор для логування перед викликом функції"""

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print(f"CALLING {func.__name__}: ARGS={args}, KWARGS={kwargs}")
        return func(*args, **kwargs)

    return wrapper


def logging_after(func):
    """Декоратор для логування після виклику функції"""

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        print(f"PROCESSED {func.__name__}: RESULT={result}")
        return result

    return wrapper


def timer(func):
    """Декоратор для вимірювання часу виконання функції"""

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        print(f"TIMER LOG: {func.__name__} took {end_time - start_time:.6f} seconds")
        return result

    return wrapper


def access_required(*allowed_roles):
    """Декоратор для перевірки прав доступу"""

    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            global current_user

            if current_user is None:
                raise PermissionError("Користувач не авторизований")

            if current_user['access_right'] not in allowed_roles:
                raise PermissionError("Недостатньо прав доступу")

            return func(*args, **kwargs)

        return wrapper

    return decorator


def sort_result(func):
    """Декоратор для сортування результату функції"""

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        if isinstance(result, list):
            return sorted(result)
        return result

    return wrapper