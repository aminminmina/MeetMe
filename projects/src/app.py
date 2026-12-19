"""Единая точка входа учебного прототипа MeetMe (Python 3.12)."""
import argparse
import json
from modules.create_room.main import create_room, join_room
from modules.preference_settings.preferences import PreferenceService, AVAILABLE_CATEGORIES
from modules.matching.matching import find_match, choose_roulette

TITLE = "MeetMe: комнаты и выбор агродосуга"


class MeetMeApp:
    def __init__(self):
        self.rooms = {}
        self.preferences = PreferenceService()
        self.catalogs = {}
        self.votes = {}

    def room(self, room_code):
        if not isinstance(room_code, str) or room_code.upper() not in self.rooms:
            raise ValueError("Комната не найдена.")
        return self.rooms[room_code.upper()]

    def active_room(self, room_code):
        room = self.room(room_code)
        if room["status"] != "active":
            raise ValueError("Комната завершена.")
        return room

    def member(self, room_code, user):
        room = self.active_room(room_code)
        if user not in room["participants"]:
            raise ValueError("Участник не входит в комнату.")
        return room

    # UC-01 / UC-02: подключение Арины
    def create(self, name):
        return create_room(name, self.rooms)

    def join(self, room_code, name):
        room = self.active_room(room_code)
        if room["room_code"] in self.catalogs:
            raise ValueError("Состав уже зафиксирован после подбора.")
        return join_room(room_code, name, self.rooms)

    # Согласованный интерфейс: идентификатор комнаты — шестизначная строка.
    # Участник — непустое уникальное имя в рамках комнаты.
    # Состояние хранится в памяти экземпляра приложения.
    # Нельзя менять состав группы после формирования каталога.
    # Перед составлением каталога группа должна состоять из 2–6 человек.

    # UC-03 / UC-04: подключение Амины
    def set_preferences(self, room_code, user, address, lat, lon, budget, categories):
        room = self.member(room_code, user)
        code = room["room_code"]
        if self.votes.get(code):
            raise ValueError("Оценивание уже началось; изменить предпочтения нельзя.")
        result = self.preferences.validate_and_save(code, user, address, lat, lon, budget, categories)
        self.catalogs.pop(code, None)
        return result

    def recommend(self, room_code):
        room = self.active_room(room_code)
        code = room["room_code"]
        if len(room["participants"]) < 2:
            raise ValueError("Нужно минимум два участника.")
        if code in self.catalogs:
            return self.catalogs[code]
        result = self.preferences.build_recommendations(code, len(room["participants"]))
        if result["status"] == "ready" and result["recommendations"]:
            self.catalogs[code] = result
        return result

    def vote(self, room_code, user, variant_id, liked):
        room = self.member(room_code, user)
        code = room["room_code"]
        catalog = self.catalogs.get(code, {}).get("recommendations", [])
        if type(variant_id) is not int or variant_id not in {v["id"] for v in catalog}:
            raise ValueError("Вариант не найден в каталоге комнаты.")
        if type(liked) is not bool:
            raise ValueError("Оценка должна быть true или false.")
        self.votes.setdefault(code, {}).setdefault(variant_id, {})[user] = liked
        return {"status": "saved", "variant_id": variant_id, "user": user, "liked": liked}

    # Согласованный интерфейс: каталог — список словарей с полем id.
    # Оценка — bool, ключ пользователя — имя из списка participants.
    # Для результата требуются оценки всех участников для каждой карточки.
    # Выбор завершает только подходящую активную комнату.
    # Отсутствие единогласия не завершает комнату до запуска рулетки.

    # UC-05 / UC-06: подключение Юлии
    def _matching_data(self, room_code):
        room = self.active_room(room_code)
        code = room["room_code"]
        catalog = self.catalogs.get(code, {}).get("recommendations", [])
        if not catalog:
            raise ValueError("Сначала сформируйте непустой каталог.")
        scores = self.votes.get(code, {})
        variants = []
        for item in catalog:
            votes = scores.get(item["id"], {})
            if any(user not in votes for user in room["participants"]):
                raise ValueError("Ожидание оценок всех участников.")
            variants.append({"id": item["id"], "name": item["name"],
                             "description": f"{item['category']}; {item['avg_check']} руб.",
                             "votes": [votes[user] for user in room["participants"]]})
        return room, variants

    def result(self, room_code):
        room, variants = self._matching_data(room_code)
        result = find_match(len(room["participants"]), variants)
        if result["room_status"] == "completed":
            room.update(status="completed", result=result)
        return result

    def roulette(self, room_code):
        room, variants = self._matching_data(room_code)
        result = choose_roulette(len(room["participants"]), variants)
        room.update(status="completed", result=result)
        return result

    # Все публичные методы возвращают словарь или возбуждают ValueError.
    # Доступность каталога и состояние проверяются до изменения данных.
    # Операции не требуют сети, СУБД или внешнего API.
    # Данные очищаются при выходе из приложения.
    # Ввод и вывод — JSON для удобства воспроизводимой демонстрации.

    def execute(self, command):
        if not isinstance(command, dict):
            raise ValueError("Команда должна быть JSON-объектом.")
        data = dict(command)
        action = data.pop("action", None)
        if action not in ("create", "join", "set_preferences", "recommend", "vote", "result", "roulette"):
            raise ValueError("Неизвестная команда.")
        try:
            return getattr(self, action)(**data)
        except TypeError as exc:
            raise ValueError("Неверные параметры команды.") from exc


def shell():
    app = MeetMeApp()
    current = None
    print(TITLE)
    print("JSON-команды: create, join, set_preferences, recommend, vote, result, roulette. exit — выход.")
    print("Категории:", ", ".join(sorted(AVAILABLE_CATEGORIES)))
    while True:
        try:
            line = input("meetme> ")
        except (EOFError, KeyboardInterrupt):
            return 0
        if line.strip() == "exit":
            return 0
        try:
            command = json.loads(line)
            if isinstance(command, dict) and command.get("action") != "create" and current:
                command.setdefault("room_code", current)
            result = app.execute(command)
            if isinstance(command, dict) and command.get("action") == "create":
                current = result["room_code"]
            print(json.dumps(result, ensure_ascii=False))
        except (ValueError, ConnectionError) as exc:
            print(json.dumps({"error": str(exc)}, ensure_ascii=False))


def main():
    parser = argparse.ArgumentParser(description=TITLE)
    parser.parse_args()
    return shell()


if __name__ == "__main__":
    raise SystemExit(main())
