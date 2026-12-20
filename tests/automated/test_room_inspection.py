"""Дополнительная проверка доступа к состоянию комнаты через публичную команду."""
import pytest


def test_room_command_active(app):
    room = app.create('Организатор')
    app.join(room['room_code'], 'Гость')
    result = app.execute({'action': 'room', 'room_code': room['room_code']})
    assert result['participants'] == ['Организатор', 'Гость']
    assert result['status'] == 'active'


def test_room_command_unknown(app):
    with pytest.raises(ValueError, match='Комната не найдена'):
        app.execute({'action': 'room', 'room_code': 'ZZZZZZ'})


def test_room_command_completed(ready_app):
    app, code = ready_app
    for user in app.room(code)['participants']:
        app.vote(code, user, 4, True)
    expected = app.result(code)
    actual = app.execute({'action': 'room', 'room_code': code})
    assert actual['status'] == 'completed'
    assert actual['result'] == expected
