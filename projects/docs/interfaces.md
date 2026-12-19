# Согласованные интерфейсы ПЗ 6

- Арина: `create_room(name, store)` -> словарь комнаты; `join_room(code, name, store)` -> та же активная комната с обновлённым составом.
- Амина: `PreferenceService.validate_and_save(...)` -> saved, `build_recommendations(...)` -> waiting/ready; каталог с уникальными int id; оценки bool по паре ID/имя.
- Юлия: `find_match(count, variants)` -> match_found/no_match; variants содержит id, name, description, votes в порядке participants; `choose_roulette(count, variants)` -> selected/статус.
- Общий `MeetMeApp` соединяет данные через room_code и participants, сохраняет итог и статус комнаты. Ошибки ввода возвращаются как ValueError; консоль показывает сообщение.
