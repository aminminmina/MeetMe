# MeetMe — совместный выбор агродосуга

Учебный проект по программной инженерии: выбор агровыставок, фермерских ярмарок, экоферм и других агролокаций для 2–6 участников с учётом бюджета, координат и оценок.

| Участница | Роль | Индивидуальный отчёт |
| --- | --- | --- |
| Потехина Арина Сергеевна | Системный аналитик, комнаты | [Отчёт](docs/md/potekhina-report.md) |
| Шабозова Амина Мирбозовна | UX/UI, предпочтения и оценки | [Отчёт](docs/md/shabozova-report.md) |
| Хакус Юлия Алексеевна | Fullstack, совпадение и рулетка | [Отчёт](docs/md/khakus-report.md) |

- [Общий отчёт](docs/README.md)
- [Исходные задания ПЗ 1–9](source-material/README.md)
- [Команда и роли](teams/README.md)
- [Подтверждения и результаты](docs/evidence.md)
- [Программная часть](projects/README.md)
- [Модули](modules/README.md)
- [Тестирование](tests/README.md)
- [Правила работы](CONTRIBUTING.md)

## Быстрый запуск

Python 3.12: `python -m projects.src.app --demo`. Без внешних зависимостей. Для ручного режима — `python -m projects.src.app`. Прототип бизнес-логики CLI; полноценный веб-интерфейс остаётся целью проекта.

## Тесты и Docker

`python -m pip install -r requirements-dev.txt` и `python -m pytest -q`. [Ручная проверка и CI](tests/README.md). `docker build -t meetme:local .`, `docker run --rm meetme:local`. [Подробности Docker и GHCR](projects/docs/docker.md).

## Результаты работы

20.12.2026: main [9ce425cdc1a099e3592a59c412db34e1dd63f9e8](https://github.com/aminminmina/MeetMe/commit/9ce425cdc1a099e3592a59c412db34e1dd63f9e8), полный локальный прогон: 33 passed in 0.20s. [Smoke main](https://github.com/aminminmina/MeetMe/actions/runs/50660531530) и [Docker delivery](https://github.com/aminminmina/MeetMe/actions/runs/50660531474) успешны.

[Ранее опубликованный и проверенный образ GHCR](https://github.com/aminminmina/MeetMe/pkgs/container/meetme): `ghcr.io/aminminmina/meetme@sha256:f9c9569194a8894436b095e5b4203cb341902fe8d8a4e1ecddbd6c92d6b48472`. Этот образ проверили Юлия и Амина. Последний PR с отчётами — [#12](https://github.com/aminminmina/MeetMe/pull/12), обе проверки main прошли.

[Таблицы ручного тестирования ПЗ 7](tests/manual/results/local-summary.md).
