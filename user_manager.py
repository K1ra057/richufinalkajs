import time
from functools import wraps
from auth import authorize


def logging_before(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"CALLING {func.__name__}: ARGS={args}, KWARGS={kwargs}")
        return func(*args, **kwargs)
    return wrapper


def logging_after(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        print(f"PROCESSED {func.__name__}: RESULT={result}")
        return result
    return wrapper


def timer(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"TIMER LOG: {func.__name__} took {end - start:.6f} seconds")
        return result
    return wrapper


def access_required(role):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            user = authorize()
            if user["access_right"] != role:
                raise PermissionError("❌ У вас недостатньо прав доступу!")
            return func(*args, **kwargs)
        return wrapper
    return decorator


def sort_result(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        return sorted(result)
    return wrapper
