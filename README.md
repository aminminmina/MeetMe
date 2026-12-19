# MeetMe — совместный выбор агродосуга

Учебный проект по программной инженерии: выбор агровыставок, фермерских ярмарок, экоферм и других агролокаций для 2–6 участников с учётом бюджета, координат и оценок.

| Участница | Роль | Индивидуальный отчёт |
| --- | --- | --- |
| Потехина Арина Сергеевна | Системный аналитик, комнаты | [Отчёт](docs/md/potekhina-report.md) |
| Шабозова Амина Мирбозовна | UX/UI, предпочтения и оценки | [Отчёт](docs/md/shabozova-report.md) |
| Хакус Юлия Алексеевна | Fullstack, совпадение и рулетка | [Отчёт](docs/md/khakus-report.md) |

- [Общий отчёт](docs/README.md)
- [Программная часть](projects/README.md)
- [Модули](modules/README.md)
- [Тестирование](tests/README.md)
- [Правила работы](CONTRIBUTING.md)

## Быстрый запуск

Python 3.12: `python -m projects.src.app --demo`. Без внешних зависимостей. Для ручного режима — `python -m projects.src.app`. Прототип бизнес-логики CLI; полноценный веб-интерфейс остаётся целью проекта.

## Тесты и Docker

`python -m pip install -r requirements-dev.txt` и `python -m pytest -q`. [Ручная проверка и CI](tests/README.md). `docker build -t meetme:local .`, `docker run --rm meetme:local`. [Подробности Docker и GHCR](projects/docs/docker.md).
