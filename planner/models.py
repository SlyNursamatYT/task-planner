"""Модели данных планировщика задач."""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date, datetime
from enum import Enum
from typing import Any, Optional


class Status(Enum):
    """Статус выполнения задачи."""

    TODO = "todo"
    IN_PROGRESS = "in_progress"
    DONE = "done"


class Priority(Enum):
    """Приоритет задачи."""

    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


@dataclass
class Task:
    """Задача планировщика.

    Атрибуты:
        id: уникальный числовой идентификатор задачи.
        title: краткое название задачи.
        description: подробное описание (может быть пустым).
        status: текущий статус (по умолчанию ``Status.TODO``).
        priority: приоритет (по умолчанию ``Priority.MEDIUM``).
        due_date: срок выполнения или ``None``, если срок не задан.
        created_at: дата и время создания задачи.
    """

    id: int
    title: str
    description: str = ""
    status: Status = Status.TODO
    priority: Priority = Priority.MEDIUM
    due_date: Optional[date] = None
    created_at: datetime = field(default_factory=datetime.now)

    def is_overdue(self, today: Optional[date] = None) -> bool:
        """Проверить, просрочена ли задача.

        Задача просрочена, если у неё задан срок, срок раньше указанной даты
        и задача ещё не выполнена.

        Параметры:
            today: дата, относительно которой выполняется проверка
                (по умолчанию — текущая дата).

        Возвращает:
            ``True``, если задача просрочена, иначе ``False``.
        """
        if self.due_date is None or self.status is Status.DONE:
            return False
        if today is None:
            today = date.today()
        return self.due_date < today

    def to_dict(self) -> dict[str, Any]:
        """Преобразовать задачу в словарь, пригодный для сохранения в JSON.

        Возвращает:
            Словарь, в котором перечисления заменены строками,
            а даты — строками в формате ISO.
        """
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "status": self.status.value,
            "priority": self.priority.value,
            "due_date": self.due_date.isoformat() if self.due_date else None,
            "created_at": self.created_at.isoformat(timespec="seconds"),
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "Task":
        """Создать задачу из словаря, полученного методом :meth:`to_dict`.

        Параметры:
            data: словарь с полями задачи.

        Возвращает:
            Новый объект ``Task``.

        Исключения:
            KeyError: если в словаре нет обязательных полей ``id`` или ``title``.
            ValueError: если статус, приоритет или дата имеют неверный формат.
        """
        due = data.get("due_date")
        created = data.get("created_at")
        return cls(
            id=int(data["id"]),
            title=data["title"],
            description=data.get("description", ""),
            status=Status(data.get("status", Status.TODO.value)),
            priority=Priority(data.get("priority", Priority.MEDIUM.value)),
            due_date=date.fromisoformat(due) if due else None,
            created_at=datetime.fromisoformat(created) if created else datetime.now(),
        )
