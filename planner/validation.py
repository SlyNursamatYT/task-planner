"""Проверка корректности данных, вводимых пользователем."""
from __future__ import annotations

from datetime import date
from typing import Iterable, Optional

MAX_TITLE_LENGTH = 100


class ValidationError(ValueError):
    """Ошибка проверки введённых данных (текст ошибки понятен пользователю)."""


def validate_title(title: str) -> str:
    """Проверить название задачи.

    Параметры:
        title: введённое пользователем название.

    Возвращает:
        Название без пробелов в начале и в конце.

    Исключения:
        ValidationError: если название пустое или длиннее ``MAX_TITLE_LENGTH`` символов.
    """
    cleaned = title.strip()
    if not cleaned:
        raise ValidationError("Название задачи не может быть пустым.")
    if len(cleaned) > MAX_TITLE_LENGTH:
        raise ValidationError(
            f"Название слишком длинное: {len(cleaned)} символов (максимум {MAX_TITLE_LENGTH})."
        )
    return cleaned
