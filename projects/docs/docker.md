# ПЗ 9: контейнеризация MeetMe

MeetMe запускается в консоли и не требует базы данных или дополнительных сервисов. Docker позволяет запустить программу на другом компьютере в той же среде.

- `Dockerfile` — инструкция для сборки образа с программой.
- `Dockerfile.test` — инструкция для сборки отдельного образа с тестами.
- `.dockerignore` — список файлов, которые не попадают в образ.

Программа работает без прав администратора (UID 10001). Данные хранятся в памяти и удаляются при завершении. Поэтому Docker Compose, сетевой порт и отдельное хранилище не нужны.

## Windows (Docker Desktop должен быть запущен)

Из корня репозитория в PowerShell:

```powershell
docker version
docker compose version
docker build -t meetme:local .
docker run --name meetme-check meetme:local
docker logs meetme-check
docker inspect --format '{{.State.ExitCode}}' meetme-check
docker rm meetme-check
docker run --rm meetme:local python -m projects.src.app --demo-roulette
docker run --rm -it meetme:local python -m projects.src.app
```

Ожидается `match_found / completed`, код 0; альтернативный сценарий `roulette / completed`. В интерактивном режиме вводите команды из projects/README.md.

Как проверить реакцию на ошибку: `docker run --name meetme-bad meetme:local python -m projects.src.app --unknown`; `docker logs meetme-bad`; `docker inspect --format '{{.State.ExitCode}}' meetme-bad` (ожидается код 2 и сообщение о неверном аргументе); `docker rm meetme-bad`. Затем повторить правильную команду и получить код 0. Не удалять чужие контейнеры.

```powershell
docker build -f Dockerfile.test -t meetme-tests:local .
docker run --rm meetme-tests:local
```

GitHub Actions автоматически выполняет две задачи:

1. `verify-image` — собирает образ и проверяет программу и тесты.
2. `publish` — после слияния в main загружает проверенный образ в GHCR (хранилище Docker-образов в GitHub).

Тег — имя версии образа. В нашем проекте он содержит номер коммита. Digest — точный идентификатор содержимого образа. По нему можно скачать именно ту версию, которую проверяли. Для публикации GitHub использует GITHUB_TOKEN с разрешением packages:write.

## Подтверждённая доставка

20.12.2026 Юлия и Амина выполнили pull и run ранее опубликованной версии по digest:
```bash
docker pull ghcr.io/aminminmina/meetme@sha256:f9c9569194a8894436b095e5b4203cb341902fe8d8a4e1ecddbd6c92d6b48472
docker run --rm ghcr.io/aminminmina/meetme@sha256:f9c9569194a8894436b095e5b4203cb341902fe8d8a4e1ecddbd6c92d6b48472
```
Результат match_found / completed. Тег sha-c2891b6b9a6a221f12e22fefe49277218fd3be31, исходный коммит c2891b6. Публикация после первоначального denied завершена повторным запуском.
Доставка после PR #11, версия main [9ce425cdc1a099e3592a59c412db34e1dd63f9e8](https://github.com/aminminmina/MeetMe/commit/9ce425cdc1a099e3592a59c412db34e1dd63f9e8): [успешный Docker delivery](https://github.com/aminminmina/MeetMe/actions/runs/50660531474). После PR #12 (коммит [8380946](https://github.com/aminminmina/MeetMe/commit/8380946)) доставка также прошла успешно. Команда выше запускает проверенный образ версии c2891b6. [Журнал результатов](../../docs/evidence.md).
