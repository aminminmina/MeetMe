import math

# Доступные категории агротуризма и досуга (согласно обновлённому ТЗ)
AVAILABLE_CATEGORIES = {
    "агровыставка",
    "фермерская ярмарка",
    "агропарк",
    "экоферма",
    "дегустация",
    "сельский туризм",
}

# Учебный справочник агролокаций (условные данные, не актуальные предложения) (координаты, средний чек, категория)
AGRO_VENUES = [
    {
        "id": 1,
        "name": "Выставка «Золотая осень» (ВДНХ, павильон АПК)",
        "category": "агровыставка",
        "avg_check": 500,
        "lat": 55.8263,
        "lon": 37.6377,
    },
    {
        "id": 2,
        "name": "Фермерская ярмарка выходного дня на Тимирязевской",
        "category": "фермерская ярмарка",
        "avg_check": 1000,
        "lat": 55.8339,
        "lon": 37.5542,
    },
    {
        "id": 3,
        "name": "Экоферма «Сыроварня и пасека»",
        "category": "экоферма",
        "avg_check": 1800,
        "lat": 55.8410,
        "lon": 37.5620,
    },
    {
        "id": 4,
        "name": "Агропарк «Полевая академия» и ботсад",
        "category": "агропарк",
        "avg_check": 400,
        "lat": 55.8355,
        "lon": 37.5580,
    },
    {
        "id": 5,
        "name": "Дегустационный зал фермерских сыров и мёда",
        "category": "дегустация",
        "avg_check": 2500,
        "lat": 55.8290,
        "lon": 37.6010,
    },
]


class PreferenceValidationError(ValueError):
    """Ошибка валидации настроек предпочтений участника."""


class PreferenceService:
    """Сервис настройки предпочтений, расчёта компромиссной зоны и подбора агролокаций (UC-03)."""

    def __init__(self, venues=None) -> None:
        self.venues = AGRO_VENUES if venues is None else venues
        # Хранилище предпочтений в памяти: {room_id: {user_id: {...}}}
        self.rooms_preferences: dict[str, dict[str, dict]] = {}

    def validate_and_save(
        self,
        room_id: str,
        user_id: str,
        address: str,
        lat: float,
        lon: float,
        budget: float,
        categories: list[str],
    ) -> dict:
        """
        Проверяет и сохраняет параметры участника комнаты (FR 5.1.3 - FR 5.1.5).
        Обрабатывает альтернативные потоки A1, A2, A3 из UC-03.
        """
        if any(not isinstance(x, str) or not x.strip() for x in (room_id, user_id)):
            raise PreferenceValidationError("Нужны идентификаторы комнаты и участника.")
        # A1: Проверка корректности адреса и координат точки старта
        if not isinstance(address, str) or not address.strip():
            raise PreferenceValidationError(
                "Адрес не найден. Уточните адрес или используйте геолокацию."
            )
        if (any(type(x) not in (int, float) or not math.isfinite(x) for x in (lat, lon))
                or not (-90.0 <= lat <= 90.0 and -180.0 <= lon <= 180.0)):
            raise PreferenceValidationError(
                "Некорректные географические координаты точки старта."
            )

        # A2: Проверка бюджета (должен быть положительным числом)
        if type(budget) not in (int, float) or not math.isfinite(budget) or budget <= 0:
            raise PreferenceValidationError(
                "Укажите корректный бюджет (положительное число)."
            )

        # A3: Проверка выбора хотя бы одной категории агродосуга
        if not isinstance(categories, list) or any(not isinstance(c, str) for c in categories):
            raise PreferenceValidationError("Категории должны быть списком строк.")
        cleaned_categories = {c.strip().lower() for c in categories if c and c.strip()}
        if not cleaned_categories:
            raise PreferenceValidationError(
                "Выберите хотя бы одну категорию агродосуга."
            )

        if not cleaned_categories.issubset(AVAILABLE_CATEGORIES):
            unknown = sorted(cleaned_categories - AVAILABLE_CATEGORIES)
            raise PreferenceValidationError(
                f"Неизвестные категории агротуризма: {', '.join(unknown)}"
            )

        room_data = self.rooms_preferences.setdefault(room_id, {})
        room_data[user_id] = {
            "address": address.strip(),
            "lat": float(lat),
            "lon": float(lon),
            "budget": float(budget),
            "categories": sorted(cleaned_categories),
        }

        return {
            "status": "saved",
            "room_id": room_id,
            "user_id": user_id,
            "saved_data": room_data[user_id],
        }

    def build_recommendations(
        self,
        room_id: str,
        total_participants: int,
        max_radius_km: float = 10.0,
    ) -> dict:
        """
        Определяет географически удобную зону и формирует список агролокаций (FR 5.1.6 - FR 5.1.7).
        Обрабатывает альтернативный поток A4 из UC-03 (ожидание остальных участников).
        """
        if type(total_participants) is not int or not 1 <= total_participants <= 6:
            raise PreferenceValidationError("Допустимо от 1 до 6 участников для расчёта.")
        if type(max_radius_km) not in (int, float) or not math.isfinite(max_radius_km) or max_radius_km <= 0:
            raise PreferenceValidationError("Радиус должен быть положительным числом.")
        room_data = self.rooms_preferences.get(room_id, {})

        # A4: Проверяем, все ли участники комнаты заполнили предпочтения
        if len(room_data) < total_participants:
            missing_count = total_participants - len(room_data)
            return {
                "status": "waiting",
                "message": f"Ожидание участников: осталось заполнить {missing_count} чел.",
                "filled_users": list(room_data.keys()),
            }

        # FR 5.1.4: При различии бюджетов ориентируемся на минимальный среди участников
        min_budget = min(user["budget"] for user in room_data.values())

        # FR 5.1.6: Расчёт географического компромисса (центроида точек старта)
        center_lat = sum(user["lat"] for user in room_data.values()) / len(room_data)
        center_lon = sum(user["lon"] for user in room_data.values()) / len(room_data)

        # Объединяем выбранные категории агродосуга участников
        selected_categories: set[str] = set()
        for user in room_data.values():
            selected_categories.update(user["categories"])

        # FR 5.1.7: Фильтрация агролокаций по бюджету, категории и радиусу от центра
        matched_venues = []
        for venue in self.venues:
            d_lat = (venue["lat"] - center_lat) * 111.0
            d_lon = (venue["lon"] - center_lon) * 111.0 * math.cos(math.radians(center_lat))
            distance_km = math.hypot(d_lat, d_lon)

            if (
                venue["avg_check"] <= min_budget
                and venue["category"] in selected_categories
                and distance_km <= max_radius_km
            ):
                matched_venues.append(
                    {
                        **venue,
                        "distance_km": round(distance_km, 2),
                    }
                )

        matched_venues.sort(key=lambda item: item["distance_km"])

        return {
            "status": "ready",
            "room_id": room_id,
            "effective_budget": min_budget,
            "compromise_zone": {
                "lat": round(center_lat, 5),
                "lon": round(center_lon, 5),
                "radius_km": max_radius_km,
            },
            "recommendations": matched_venues,
        }


if __name__ == "__main__":
    service = PreferenceService()
    print("=== Проверка модуля «Настройка предпочтений» (UC-03, Агротуризм) ===")
    print("Доступные категории:", ", ".join(sorted(AVAILABLE_CATEGORIES)))
    print("-" * 65)

    try:
        room = input("Введите ID комнаты (например, ROOM-01): ").strip() or "ROOM-01"
        user = input("Введите ID пользователя (например, amina): ").strip() or "amina"
        addr = input("Введите адрес старта (например, Лиственничная аллея, 2): ")
        lat = float(input("Широта (например, 55.834): "))
        lon = float(input("Долгота (например, 37.555): "))
        budg_raw = input("Введите допустимый бюджет на человека (руб.): ")
        budg = float(budg_raw)
        cats_raw = input("Введите категории через запятую (например, агровыставка, фермерская ярмарка): ")
        cats = cats_raw.split(",")

        save_res = service.validate_and_save(
            room_id=room,
            user_id=user,
            address=addr,
            lat=lat,
            lon=lon,
            budget=budg,
            categories=cats,
        )
        print("\n[УСПЕХ] Предпочтения сохранены:", save_res["saved_data"])

        rec_res = service.build_recommendations(room_id=room, total_participants=1)
        print("\n[РЕЗУЛЬТАТ] Подобранные агролокации:")
        print(f"Общий бюджет: {rec_res['effective_budget']} руб. | Центр зоны: {rec_res['compromise_zone']}")
        if rec_res["recommendations"]:
            for v in rec_res["recommendations"]:
                print(f" - {v['name']} ({v['category']}), чек ~{v['avg_check']} руб., {v['distance_km']} км")
        else:
            print(" Подходящих агролокаций по заданным фильтрам не найдено.")

    except ValueError as err:
        print(f"\n[ОШИБКА ВАЛИДАЦИИ]: {err}")

        