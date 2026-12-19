import random
import string

# Симуляция базы данных
rooms_db = {}

def generate_unique_code(length=6, store=None):
    """Генерирует уникальный код комнаты, проверяя его наличие в БД."""
    store = rooms_db if store is None else store
    while True:
        code = ''.join(random.choices(string.ascii_uppercase + string.digits, k=length))
        if code not in store:
            return code

def create_room(organizer_name, store=None):
    """
    Основная логика модуля создания комнаты.
    Возвращает словарь с данными комнаты или выбрасывает исключение.
    """
    if not isinstance(organizer_name, str) or not organizer_name.strip():
        raise ValueError("Имя организатора не может быть пустым.")

    # Симуляция сбоя сервера (как в вашей UML диаграмме alt)
    if organizer_name.lower() == "error":
        raise ConnectionError("Не удалось создать комнату. Попробуйте позже.")

    store = rooms_db if store is None else store
    room_code = generate_unique_code(store=store)
    
    # Создаем запись (симуляция БД)
    room_data = {
        "room_code": room_code,
        "organizer": organizer_name.strip(),
        "status": "active",
        "invite_link": f"https://meetme.app/room/{room_code}",
        "participants": [organizer_name.strip()]
    }
    store[room_code] = room_data
    
    return room_data

def run_cli():
    """Интерфейс для ручного тестирования модуля."""
    print("=== Система MeetMe: Создание комнаты ===")
    
    organizer = input("Введите ваше имя (Организатор): ")
    
    # Шаг подтверждения из Sequence Diagram
    confirm = input(f"Создать комнату для '{organizer}'? (y/n): ").strip().lower()
    
    if confirm != 'y':
        print("Создание комнаты отменено пользователем.")
        return

    try:
        room = create_room(organizer)
        print("\n[УСПЕХ] Комната успешно создана!")
        print(f"Код комнаты: {room['room_code']}")
        print(f"Ссылка для приглашения: https://meetme.app/room/{room['room_code']}")
        print(f"Ожидание подключения участников...")
        
    except ValueError as e:
        print(f"\n[ОШИБКА ВАЛИДАЦИИ] {e}")
    except ConnectionError as e:
        print(f"\n[ОШИБКА СЕРВЕРА] {e}")

if __name__ == "__main__":
    run_cli()
