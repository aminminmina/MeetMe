# TC-matching

Предусловия для всех случаев: новый экземпляр, тестовые данные в памяти. Запуск из корня: `python -m tests.manual.run_case ID`. Стенд выводит шаги и факты, статус выставляет проверяющий после сравнения.

## TC-M01. Единогласие
Автор: Шабозова А.М.. Связь: ФТ-09 / UC-05. Метод: позитивный.
Шаги и данные:
1. `{"action": "create", "name": "Организатор"}`
2. `{"action": "join", "name": "Участник"}`
3. `{"action": "set_preferences", "user": "Организатор", "address": "Учебная точка", "lat": 55.834, "lon": 37.555, "budget": 800, "categories": ["агропарк"]}`
4. `{"action": "set_preferences", "user": "Участник", "address": "Учебная точка", "lat": 55.834, "lon": 37.555, "budget": 500, "categories": ["агропарк"]}`
5. `{"action": "recommend"}`
6. `{"action": "vote", "user": "Организатор", "liked": true, "variant_id": 4}`
7. `{"action": "vote", "user": "Участник", "liked": true, "variant_id": 4}`
8. `{"action": "result"}`
Ожидаемый результат: match_found, выбран id 4, комната completed.

## TC-M02. Не все оценки
Автор: Шабозова А.М.. Связь: ФТ-09 / UC-05 alt. Метод: негативный.
Шаги и данные:
1. `{"action": "create", "name": "Организатор"}`
2. `{"action": "join", "name": "Участник"}`
3. `{"action": "set_preferences", "user": "Организатор", "address": "Учебная точка", "lat": 55.834, "lon": 37.555, "budget": 800, "categories": ["агропарк"]}`
4. `{"action": "set_preferences", "user": "Участник", "address": "Учебная точка", "lat": 55.834, "lon": 37.555, "budget": 500, "categories": ["агропарк"]}`
5. `{"action": "recommend"}`
6. `{"action": "vote", "user": "Организатор", "liked": true, "variant_id": 4}`
7. `{"action": "result"}`
Ожидаемый результат: Ошибка ожидания всех оценок; active.

## TC-M03. Нет совпадения
Автор: Шабозова А.М.. Связь: ФТ-09 / UC-05 alt. Метод: альтернативный.
Шаги и данные:
1. `{"action": "create", "name": "Организатор"}`
2. `{"action": "join", "name": "Участник"}`
3. `{"action": "set_preferences", "user": "Организатор", "address": "Учебная точка", "lat": 55.834, "lon": 37.555, "budget": 800, "categories": ["агропарк"]}`
4. `{"action": "set_preferences", "user": "Участник", "address": "Учебная точка", "lat": 55.834, "lon": 37.555, "budget": 500, "categories": ["агропарк"]}`
5. `{"action": "recommend"}`
6. `{"action": "vote", "user": "Организатор", "liked": true, "variant_id": 4}`
7. `{"action": "vote", "user": "Участник", "liked": false, "variant_id": 4}`
8. `{"action": "result"}`
Ожидаемый результат: no_match, selected null; active.

## TC-M04. Рулетка
Автор: Шабозова А.М.. Связь: ФТ-10 / UC-06. Метод: позитивный.
Шаги и данные:
1. `{"action": "create", "name": "Организатор"}`
2. `{"action": "join", "name": "Участник"}`
3. `{"action": "set_preferences", "user": "Организатор", "address": "Учебная точка", "lat": 55.834, "lon": 37.555, "budget": 800, "categories": ["агропарк"]}`
4. `{"action": "set_preferences", "user": "Участник", "address": "Учебная точка", "lat": 55.834, "lon": 37.555, "budget": 500, "categories": ["агропарк"]}`
5. `{"action": "recommend"}`
6. `{"action": "vote", "user": "Организатор", "liked": true, "variant_id": 4}`
7. `{"action": "vote", "user": "Участник", "liked": false, "variant_id": 4}`
8. `{"action": "result"}`
9. `{"action": "roulette"}`
Ожидаемый результат: Сначала no_match, затем roulette; id 4, completed.

## TC-M05. Рулетка при совпадении
Автор: Шабозова А.М.. Связь: ФТ-10 / UC-06 alt. Метод: негативный.
Шаги и данные:
1. `{"action": "create", "name": "Организатор"}`
2. `{"action": "join", "name": "Участник"}`
3. `{"action": "set_preferences", "user": "Организатор", "address": "Учебная точка", "lat": 55.834, "lon": 37.555, "budget": 800, "categories": ["агропарк"]}`
4. `{"action": "set_preferences", "user": "Участник", "address": "Учебная точка", "lat": 55.834, "lon": 37.555, "budget": 500, "categories": ["агропарк"]}`
5. `{"action": "recommend"}`
6. `{"action": "vote", "user": "Организатор", "liked": true, "variant_id": 4}`
7. `{"action": "vote", "user": "Участник", "liked": true, "variant_id": 4}`
8. `{"action": "roulette"}`
Ожидаемый результат: Отказ: есть совпадение; active.

## TC-M06. Недопустимая оценка
Автор: Шабозова А.М.. Связь: ФТ-08 / UC-04 alt. Метод: негативный.
Шаги и данные:
1. `{"action": "create", "name": "Организатор"}`
2. `{"action": "join", "name": "Участник"}`
3. `{"action": "set_preferences", "user": "Организатор", "address": "Учебная точка", "lat": 55.834, "lon": 37.555, "budget": 800, "categories": ["агропарк"]}`
4. `{"action": "set_preferences", "user": "Участник", "address": "Учебная точка", "lat": 55.834, "lon": 37.555, "budget": 500, "categories": ["агропарк"]}`
5. `{"action": "recommend"}`
6. `{"action": "vote", "user": "Организатор", "liked": "yes", "variant_id": 4}`
Ожидаемый результат: Ошибка bool; active.
