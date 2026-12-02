# Changelog

Формат основан на [Keep a Changelog](https://keepachangelog.com/ru/1.1.0/).

## [0.1.0] — 2026-12-02

Первый учебный релиз.

### Added
- Перечисления `Status` и `Priority` (`planner/models.py`).
- Класс `Task` с методами `is_overdue()`, `to_dict()` и `from_dict()`.
- Исключение `ValidationError` и функции проверки ввода `validate_title()`, `parse_due_date()`, `parse_choice()` (`planner/validation.py`).
- Модульные тесты для модели и проверки ввода (19 тестов).
- Документация: `README.md`, `docs/WBS.md`, `PERT.md`.

### Changed
- В `README.md` добавлена инструкция по запуску тестов.

### Fixed
- Нет исправлений: в этой версии багфиксов не было.

### Known limitations
- Нет консольного меню, хранения в JSON, операций создания, просмотра, изменения статуса и удаления задач (Issues #2–#6, #8, #9).
- Запускаемого приложения пока нет, работоспособность проверяется только тестами.
