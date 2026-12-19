"""MeetMe: определение общего совпадения (UC-05)."""

import json
import random
import sys
from pathlib import Path


def find_match(participant_count: int, variants: list) -> dict:
    """Проверить оценки и вернуть результат общего выбора."""
    if type(participant_count) is not int or not 2 <= participant_count <= 6:
        raise ValueError("Допустимо от двух до шести участников.")
    if not isinstance(variants, list) or not variants:
        raise ValueError("Список вариантов должен быть непустым.")

    matches = []
    ids = set()
    for variant in variants:
        if not isinstance(variant, dict):
            raise ValueError("Каждый вариант должен быть объектом.")
        variant_id = variant.get("id")
        name = variant.get("name")
        description = variant.get("description")
        votes = variant.get("votes")
        if type(variant_id) is not int or variant_id < 1 or variant_id in ids:
            raise ValueError("Идентификаторы должны быть положительными и уникальными.")
        ids.add(variant_id)
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Название варианта не должно быть пустым.")
        if not isinstance(description, str):
            raise ValueError("Описание варианта должно быть строкой.")
        if not isinstance(votes, list) or len(votes) != participant_count:
            raise ValueError(f"Вариант {variant_id}: нужны оценки всех участников.")
        if any(type(vote) is not bool for vote in votes):
            raise ValueError("Допустимые оценки: true или false.")
        if all(votes):
            matches.append({"id": variant_id, "name": name, "description": description})

    if matches:
        return {
            "status": "match_found",
            "matches": matches,
            "selected": matches[0],
            "room_status": "completed",
            "message": "Общее совпадение. Выбор завершён.",
        }
    return {
        "status": "no_match",
        "matches": [],
        "selected": None,
        "room_status": None,
        "message": "Общее совпадение не найдено. Воспользуйтесь рулеткой?",
    }


def choose_roulette(participant_count, variants, rng=None):
    """UC-06: случайный выбор из лидеров по числу одобрений при отсутствии совпадения."""
    check = find_match(participant_count, variants)
    if check["status"] != "no_match":
        raise ValueError("Рулетка недоступна: есть общее совпадение.")
    highest = max(sum(v["votes"]) for v in variants)
    leaders = [v for v in variants if sum(v["votes"]) == highest]
    chosen = (rng or random).choice(leaders)
    return {"status": "roulette", "selected": {k: chosen[k] for k in ("id", "name", "description")},
            "room_status": "completed", "message": "Выбор рулеткой завершён."}


def main() -> int:
    try:
        raw = (Path(sys.argv[1]).read_text(encoding="utf-8-sig")
               if len(sys.argv) > 1 else input("Введите данные в формате JSON: "))
        data = json.loads(raw)
        if not isinstance(data, dict):
            raise ValueError("Входные данные должны быть JSON-объектом.")
        result = find_match(data.get("participant_count"), data.get("variants"))
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0
    except (OSError, EOFError, UnicodeError, json.JSONDecodeError) as error:
        print("Не удалось обработать результаты. Обновите страницу.")
        print(f"Причина: {error}")
        return 1
    except ValueError as error:
        print(f"Ошибка входных данных: {error}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
