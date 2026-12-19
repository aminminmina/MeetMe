# TC-e2e

Предусловия для всех случаев: новый экземпляр, тестовые данные в памяти. Запуск из корня: `python -m tests.manual.run_case ID`. Стенд выводит шаги и факты, статус выставляет проверяющий после сравнения.

## TC-E01. Сквозной выбор места
Автор: Команда. Связь: ФТ-01–09 / UC-01–05. Метод: интеграционный.
Шаги и данные:
1. `{"action": "create", "name": "Организатор"}`
2. `{"action": "join", "name": "Участник"}`
3. `{"action": "set_preferences", "user": "Организатор", "address": "Учебная точка", "lat": 55.834, "lon": 37.555, "budget": 800, "categories": ["агропарк"]}`
4. `{"action": "set_preferences", "user": "Участник", "address": "Учебная точка", "lat": 55.834, "lon": 37.555, "budget": 500, "categories": ["агропарк"]}`
5. `{"action": "recommend"}`
6. `{"action": "vote", "user": "Организатор", "liked": true, "variant_id": 4}`
7. `{"action": "vote", "user": "Участник", "liked": true, "variant_id": 4}`
8. `{"action": "result"}`
Ожидаемый результат: Создание, подключение, бюджет 500, каталог id 4, оценки, match_found и completed; итог в комнате.
