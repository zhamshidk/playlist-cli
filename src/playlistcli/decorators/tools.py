"""Декораторы для логирования, подсчёта и повторения вызовов."""

import functools
from typing import Any, Callable


def log_calls(func: Callable) -> Callable:
    """Выводит информацию о вызове функции и её результате."""

    @functools.wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        print(f"Вызов функции: {func.__name__}")
        print(f"Аргументы: {args}, {kwargs}")

        result = func(*args, **kwargs)

        print(f"Результат: {result}")
        return result

    return wrapper


def count_calls(func: Callable) -> Callable:
    """Подсчитывает количество вызовов функции."""

    @functools.wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        wrapper.call_count += 1
        return func(*args, **kwargs)

    wrapper.call_count = 0
    return wrapper


def retry(times: int = 3) -> Callable:
    """Повторяет вызов функции при возникновении исключения."""

    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            last_exception = None

            for attempt in range(times):
                try:
                    return func(*args, **kwargs)
                except Exception as error:
                    last_exception = error
                    print(
                        f"Попытка {attempt + 1} не удалась: {error}"
                    )

            raise last_exception

        return wrapper

    return decorator


__all__ = ["log_calls", "count_calls", "retry"]