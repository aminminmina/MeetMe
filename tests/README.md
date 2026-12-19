# Тестирование

ПЗ 7: [ручные тест-кейсы, стенд и журнал](manual/README.md). Запуск: `python -m tests.manual.run_case all`, вручную сопоставить результаты и выставить статусы.

## ПЗ 8

Из корня, Python 3.12. Создание среды Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
.venv\Scripts\python.exe -m pytest -q
.venv\Scripts\python.exe -m pytest -m smoke -q
.venv\Scripts\python.exe -m pytest -m 'not smoke' -q
```

Linux/macOS: `python3 -m venv .venv`, `.venv/bin/python -m pip install -r requirements-dev.txt`, далее `.venv/bin/python -m pytest ...`. В тестах используются свежие экземпляры приложения и сервисов, без внешнего API. `test_rooms.py` связан с R01–07, `test_preferences.py` с P01–07, `test_matching.py` с M01–06, `test_integration.py` с E01. `unittest`-класс запускается через pytest вместе с другими тестами. pytest.ini содержит markers integration и smoke.

Три workflow: features.yml — без smoke в рабочих ветках, pr.yml — весь набор до merge, smoke.yml — smoke после merge в main. Реальные удалённые статусы смотрите во вкладке Actions и Checks у PR; не считайте локальный запуск удалённым CI.
