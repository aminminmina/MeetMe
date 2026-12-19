"""TC-R01–07, проверяем комнаты и регрессию BUG-01."""
import re
import unittest
import pytest
from modules.create_room.main import create_room, join_room


class TestRoomUnittest(unittest.TestCase):
    def test_tc_r01_create(self):
        store = {}
        room = create_room('Арина', store)
        self.assertRegex(room['room_code'], r'^[A-Z0-9]{6}$')
        self.assertEqual(room['participants'], ['Арина'])
        self.assertEqual(room['status'], 'active')
        self.assertIs(store[room['room_code']], room)


@pytest.mark.parametrize('name', ['', '   ', None])
def test_tc_r02_empty(name):
    store = {}
    with pytest.raises(ValueError, match='Имя организатора'):
        create_room(name, store)
    assert not store


def test_tc_r03_join(app):
    code = app.create('Арина')['room_code']
    assert app.join(code, 'Гость')['participants'] == ['Арина', 'Гость']


def test_tc_r04_unknown(app):
    with pytest.raises(ValueError, match='Комната не найдена'):
        app.join('BAD', 'Гость')


def test_tc_r05_capacity(app):
    code = app.create('Арина')['room_code']
    for i in range(5):
        app.join(code, f'Гость {i}')
    assert len(app.room(code)['participants']) == 6
    with pytest.raises(ValueError, match='Комната заполнена'):
        app.join(code, 'Седьмой')
    assert len(app.room(code)['participants']) == 6


def test_tc_r06_invite_regression(app):
    room = app.create('Арина')
    assert app.join(room['invite_link'], 'Гость')['participants'] == ['Арина', 'Гость']


def test_tc_r07_duplicate(app):
    code = app.create('Арина')['room_code']
    with pytest.raises(ValueError, match='Имя уже используется'):
        app.join(code, 'арина')
    assert app.room(code)['participants'] == ['Арина']
