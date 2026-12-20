# ПЗ 9: контейнеризация MeetMe

Это CLI-прототип Python без БД, зависимых сервисов и сетевого порта. Поэтому Compose, постоянный том, HTTP health-check и удалённый сервер не нужны. Данные живут в памяти процесса, при завершении удаляются. Не нужно публиковать пользовательские данные. `Dockerfile` запускает сквозной сценарий; `Dockerfile.test` запускает весь pytest-набор и возвращает его exit code. Образы используют обычного пользователя UID 10001, не содержат секретов, локальных отчётов и Git.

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

Контролируемый отказ: `docker run --name meetme-bad meetme:local python -m projects.src.app --unknown`; `docker logs meetme-bad`; `docker inspect --format '{{.State.ExitCode}}' meetme-bad` (ожидается код 2 и сообщение argparse); `docker rm meetme-bad`. Затем повторить правильную команду и получить код 0. Не удалять чужие контейнеры.

```powershell
docker build -f Dockerfile.test -t meetme-tests:local .
docker run --rm meetme-tests:local
```

После успешных тестов и сборки на main GitHub Actions передаёт именно проверенный runtime-образ через tar между jobs. Публикация в GHCR только при успешном verify-image и push main, а не PR. SHA-тег `ghcr.io/aminminmina/meetme:sha-<commit>`. В GitHub Actions откройте publish → Publish to GHCR и скопируйте digest вида sha256:… из действительного вывода. Другой участник выполняет `docker pull ghcr.io/aminminmina/meetme@sha256:...` и `docker run --rm ghcr.io/aminminmina/meetme@sha256:...`. Подставить фактический digest, не фиктивный. Если пакет приватный, согласованный пользователь с правом чтения авторизуется через безопасный `docker login ghcr.io`; токен не размещать в коде/отчёте. Не изменять видимость пакета без согласования.

Для PR требуются `quality` и `verify-image`, обе зелёные; publish пропускается. Для main — smoke и полный контейнерный прогон, публикация зависит от verify-image. В Actions сохранить ссылки на реальный успешный и отказавший PR. Можно повторно применить демонстрационное изменение теста из ПЗ 8 на новой ветке; после красных проверок вернуть значение и закрыть PR без слияния.

## Подтверждённая доставка

20.12.2026 Юлия и Амина выполнили pull и run ранее опубликованной версии по digest:
```bash
docker pull ghcr.io/aminminmina/meetme@sha256:f9c9569194a8894436b095e5b4203cb341902fe8d8a4e1ecddbd6c92d6b48472
docker run --rm ghcr.io/aminminmina/meetme@sha256:f9c9569194a8894436b095e5b4203cb341902fe8d8a4e1ecddbd6c92d6b48472
```
Результат match_found / completed. Тег sha-c2891b6b9a6a221f12e22fefe49277218fd3be31, исходный коммит c2891b6. Публикация после первоначального denied завершена повторным запуском.
Последняя доставка после объединения изменений в main [9ce425cdc1a099e3592a59c412db34e1dd63f9e8](https://github.com/aminminmina/MeetMe/commit/9ce425cdc1a099e3592a59c412db34e1dd63f9e8): [успешный Docker delivery](https://github.com/aminminmina/MeetMe/actions/runs/50660531474). Новый digest отдельно не подтверждён; указанная выше команда относится к проверенному предыдущему образу. [Журнал результатов](../../docs/evidence.md).
