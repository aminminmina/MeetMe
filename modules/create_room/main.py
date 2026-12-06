import random
import string
import sys

# Симуляция базы данных
rooms_db = {}

def generate_unique_code(length=6):
    """Генерирует уникальный код комнаты, проверяя его наличие в БД."""
    while True:
        code = ''.join(random.choices(string.ascii_uppercase + string.digits, k=length))
        if code not in rooms_db:
            return code

def create_room(organizer_name):
    """
    Основная логика модуля создания комнаты.
    Возвращает словарь с данными комнаты или выбрасывает исключение.
    """
    if not organizer_name or not organizer_name.strip():
        raise ValueError("Имя организатора не может быть пустым.")

    # Симуляция сбоя сервера (как в вашей UML диаграмме alt)
    if organizer_name.lower() == "error":
        raise ConnectionError("Не удалось создать комнату. Попробуйте позже.")

    # Генерируем код
    room_code = generate_unique_code()
    
    # Создаем запись (симуляция БД)
    room_data = {
        "room_code": room_code,
        "organizer": organizer_name.strip(),
        "status": "active",
        "participants": [organizer_name.strip()]
    }
    rooms_db[room_code] = room_data
    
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
