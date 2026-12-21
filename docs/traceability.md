# Матрица трассируемости

Требования F1–F11 приведены в [описании](project-description.md). Обозначения F01–F08 с ведущим нулём относятся только к стрелкам DFD. Пути [API](api.md) даны от /api/, R означает rooms/{code}/. Серверный код расположен в [outings](../backend/outings/), общие сценарии в [MeetMeApp](../projects/src/app.py).

## Функции [IDEF0](idef0.md) и требования

| Код | Содержание | Реализация | Проверка |
| --- | --- | --- | --- |
| A0 · F1–F11 | Согласование места | views.py, services.py, MeetMeApp | test_selection.py |
| A1 · F1 | Регистрация и вход | RegisterView, auth/login/, auth/logout/ | test_auth.py |
| A1 · F2–F4 | Состав, приглашение, управление | RoomViewSet, rooms/, rooms/join/, R, services.create_room и join_room | test_rooms.py |
| A2 · F5–F6 | Подбор | R/preferences/, R/recommend/, services.restore | test_selection.py |
| A21 · F5 | Проверка анкеты | PreferenceSerializer, PreferenceService.validate_and_save | test_waiting_and_empty_selection |
| A22 · F6 | Средняя точка и условия | [PreferenceService](../modules/preference_settings/preferences.py), build_recommendations | tests/automated/test_preferences.py |
| A23 · F6, F11 | Фильтр и справочник | build_recommendations, services.recommend, VenueViewSet, load_demo | test_venues.py, test_demo.py |
| A3 · F7 | Оценки | R/vote/, services.vote | test_unanimous_result |
| A3 · F8–F10 | Итог | R/result/, R/roulette/, services.finish, [find_match и choose_roulette](../modules/matching/matching.py) | test_unanimous_result, test_roulette_and_catalog_snapshot |

## [ER-01](data-model.md) и хранилища

| Объект | Модель | Таблица | Где используется |
| --- | --- | --- | --- |
| D1 Учётная запись | django.contrib.auth.models.User | auth_user | Регистрация, сессия, роли |
| D1 Комната | Room | outings_room | Код, состав через Member, снимки каталога и итога |
| D1 Участие | Member | outings_member | Соединение пользователя с комнатой |
| D2 Условия | Preference | outings_preference | Восстановление личных условий |
| D3 Место | Venue | outings_venue | Справочник и отбор |
| D4 Оценка | Vote | outings_vote | Проверка полноты, подсчёт |

Имена пяти прикладных моделей соответствуют [models.py](../backend/outings/models.py). Ограничения проверяет StorageTests в tests.py.

## Потоки [DFD](dfd.md)

| Стрелка | Данные | Точка реализации |
| --- | --- | --- |
| F01 | Заявка, приглашение | POST rooms/, rooms/join/ |
| F02 | Состав и код | RoomSerializer, GET R |
| F03 | Условия | POST или PUT R/preferences/ |
| F04 | Подборка | POST R/recommend/, GET R |
| F05 | Оценки и запрос итога | POST R/vote/, R/result/, R/roulette/ |
| F06 | Свои оценки и итог | GET R/vote/, GET R/result/, GET R |
| F07 | Изменения места | POST venues/, PUT, PATCH, DELETE venues/{id}/ |
| F08 | Записи справочника | GET venues/ и venues/{id}/ |
| S1 | Комната и участие | services.create_room и join_room → D1 |
| S2 | Пользователь и состав | D1 → get_queryset, restore |
| S3, S3а | Анкета и сброс снимка | services.preferences → D2, D1 |
| S3, S3б | Каталог | services.recommend → D1 |
| S4, S4а | Права, статус и голоса | D1, D4 → membership, restore |
| S4, S4б | Состав и условия | D1, D2 → restore |
| S4, S4в | Места и каталог | D3, D1 → recommend |
| S5 | Оценка и результат | services.vote → D4, services.finish → D1 |
| S6 | Состав, снимок и голоса | D1, D4 → restore, MeetMeApp._matching_data |
| S7 | Карточка | VenueSerializer → D3 |
| S8 | Места и ссылки | D3, D1, D4 → VenueViewSet, perform_destroy |
| T1 | Код группы | R, идентификатор Room.code в restore |
| T2 | Фильтры или ожидание | Локальные данные build_recommendations → recommend |

## Задачи [BP-01](bpmn.md)

| Задача | Исполнитель и действие | Где проверять |
| --- | --- | --- |
| B1 | Организатор создаёт комнату и лично передаёт код | POST rooms/, С1 |
| B2 | Приглашённые вступают, каждый заполняет анкету | rooms/join/, R/preferences/, С2 |
| B3 | Сервер подбирает места | services.recommend, С1–С2 |
| B4 | Каждый человек оценивает все варианты | R/vote/, С1 |
| B5 | Организатор запрашивает итог | POST R/result/, С3 |
| B6 | Сервер проверяет оценки | MeetMeApp.result, С1 и С3 |
| B7 | Организатор соглашается на рулетку | POST R/roulette/, С3 |
| B8 | Сервер выбирает лидера | choose_roulette, С3 |
| B9 | Сервер записывает итог | services.finish → Room.result, С1 и С3 |

Перспектива следующего семестра — клиент React для регистрации, комнат, анкет, карточек и результата через те же маршруты. Сейчас задачи человека воспроизводятся в интерфейсе DRF.
