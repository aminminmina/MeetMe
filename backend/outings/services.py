"""Восстановление состояния одной комнаты для существующих сценариев MeetMe."""
from rest_framework.exceptions import ValidationError

from modules.create_room.main import normalize_room_code
from projects.src.app import MeetMeApp

from .models import Member, Room


def run(operation, *args, **kwargs):
    try:
        return operation(*args, **kwargs)
    except (ValueError, ConnectionError) as error:
        raise ValidationError(str(error)) from error


def create_room(user, title):
    app = MeetMeApp()
    app.rooms = dict.fromkeys(Room.objects.values_list("code", flat=True))
    data = run(app.create, user.username)
    room = Room.objects.create(code=data["room_code"], organizer=user, title=title)
    Member.objects.create(room=room, user=user)
    return room


def restore(room):
    app = MeetMeApp()
    app.rooms[room.code] = {
        "room_code": room.code,
        "organizer": room.organizer.username,
        "status": room.status,
        "participants": list(room.members.values_list("user__username", flat=True)),
    }
    if room.catalog:
        app.catalogs[room.code] = room.catalog
    return app


def join_room(user, invitation):
    code = run(normalize_room_code, invitation)
    try:
        room = Room.objects.get(code=code)
    except Room.DoesNotExist as error:
        raise ValidationError("Комната не найдена.") from error
    run(restore(room).join, code, user.username)
    Member.objects.create(room=room, user=user)
    return room
