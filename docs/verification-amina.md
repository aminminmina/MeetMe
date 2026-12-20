# Отчёт о проверке — Амина (MeetMe, финальный этап ПЗ 5–9)

- **Ветка:** `feature/amina-final-check` (целевая ветка PR: `main`)
- **Дата проверки:** 2026-12-20
- **Проверяемое изменение:** подсказка при пустом каталоге (`projects/src/app.py`) и автотест `tests/automated/test_empty_catalog_feedback.py`
- **Связанные документы в репозитории:** `docs/evidence.md`, `docs/doc/shabozova-report.docx`

## Автоматизированные проверки

- Команда: `python -m pytest -v` (в `.venv` модуль `pytest` не был установлен в текущей сессии)
- Результат: `30 passed` (по зафиксированному ранее прогону; в текущем окне выполнены проверки `TC-M01`–`TC-M06`)

## Ручные проверки (модуль Юлии: совпадения и рулетка)

| ID | Ожидание | Статус | Факт |
| :--- | :--- | :---: | :--- |
| TC-M01 | `match_found`; `id 4`; `completed` | `p` | `status: match_found`, `selected.id = 4`, `room_status = completed` |
| TC-M02 | Ошибка ожидания оценок; `active` | `p` | `ValueError: Ожидание оценок всех участников.`, `room_status = active` |
| TC-M03 | `no_match`; `selected null`; `active` | `p` | `status: no_match`, `selected: None`, `room_status = active` |
| TC-M04 | `no_match` -> `roulette`; `id 4`; `completed` | `p` | `no_match` -> `status: roulette`, `selected.id = 4`, `room_status = completed` |
| TC-M05 | Отказ рулетки при общем совпадении; active | p | Рулетка недоступна: есть общее совпадение. Статус комнаты: active. |
| TC-M06 | `liked = "yes"` -> ошибка типа `bool`; `active` | `p` | `ValueError: Оценка должна быть true или false.`, `room_status = active` |

## Примечание

Интерактивный диалог `apply.py` прерывался из-за состояния ветки, прокси и отсутствия `pytest` в `.venv`; сценарии `TC-M01`–`TC-M06` прогнаны напрямую через `MeetMeApp`, результаты задокументированы вручную.
