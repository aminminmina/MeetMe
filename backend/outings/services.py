"""Восстановление состояния одной комнаты для существующих сценариев MeetMe."""
from rest_framework.exceptions import ValidationError

from modules.create_room.main import normalize_room_code
from projects.src.app import MeetMeApp

from .models import Member, Preference, Room, Venue, Vote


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
    for pref in Preference.objects.filter(member__room=room).select_related("member__user"):
        run(app.preferences.validate_and_save, room.code, pref.member.user.username,
            pref.address, pref.lat, pref.lon, pref.budget, pref.categories)
    for vote in Vote.objects.filter(member__room=room).select_related("member__user"):
        app.votes.setdefault(room.code, {}).setdefault(vote.venue_id, {})[
            vote.member.user.username
        ] = vote.liked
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


def preferences(room, member, data):
    app = restore(room)
    if data is None:
        run(app.active_room, room.code)
        if app.votes:
            raise ValidationError("Оценивание уже началось.")
        Preference.objects.filter(member=member).delete()
    else:
        saved = run(app.set_preferences, room.code, member.user.username, **data)
        Preference.objects.update_or_create(member=member, defaults=saved["saved_data"])
    room.catalog = None
    room.save(update_fields=["catalog"])


def recommend(room):
    app = restore(room)
    app.preferences.venues = Venue.objects.order_by("id").values()
    result = run(app.recommend, room.code)
    if not room.catalog and result.get("recommendations"):
        room.catalog = result
        room.save(update_fields=["catalog"])
    return result


def vote(room, member, variant_id, liked):
    app = restore(room)
    response = run(app.vote, room.code, member.user.username, variant_id, liked)
    Vote.objects.update_or_create(member=member, venue_id=variant_id, defaults={"liked": liked})
    return response


def finish(room, *, roulette=False):
    app = restore(room)
    outcome = run(app.roulette if roulette else app.result, room.code)
    if outcome["room_status"] == "completed":
        room.result = outcome
        room.save(update_fields=["result"])
    return outcome
