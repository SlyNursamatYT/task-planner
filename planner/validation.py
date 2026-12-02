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


def parse_due_date(text: str) -> Optional[date]:
    """Преобразовать введённый срок выполнения в дату.

    Параметры:
        text: строка в формате ``ГГГГ-ММ-ДД``; пустая строка означает «срок не задан».

    Возвращает:
        Объект ``date`` или ``None``, если строка пустая.

    Исключения:
        ValidationError: если формат строки неверный или такой даты не существует.
    """
    cleaned = text.strip()
    if not cleaned:
        return None
    try:
        return date.fromisoformat(cleaned)
    except ValueError:
        raise ValidationError(
            f"Неверная дата «{cleaned}». Используйте формат ГГГГ-ММ-ДД, например 2026-12-31."
        ) from None


def parse_choice(text: str, allowed: Iterable[str]) -> str:
    """Проверить, что введённое значение входит в список допустимых.

    Регистр и пробелы по краям не учитываются.

    Параметры:
        text: введённое значение.
        allowed: допустимые значения (например, ``["low", "medium", "high"]``).

    Возвращает:
        Значение в нижнем регистре.

    Исключения:
        ValidationError: если значение не входит в ``allowed``.
    """
    options = [item.lower() for item in allowed]
    value = text.strip().lower()
    if value not in options:
        raise ValidationError(f"Недопустимое значение «{text.strip()}». Допустимо: {', '.join(options)}.")
    return value
