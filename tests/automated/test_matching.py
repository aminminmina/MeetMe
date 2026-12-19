"""TC-M01–06. Результат и альтернативы."""
import random
import pytest
from modules.matching.matching import find_match, choose_roulette


def variants(votes):
    return [{'id': 4, 'name': 'Агропарк', 'description': 'Учебный объект', 'votes': votes}]


def test_tc_m01_match():
    result = find_match(2, variants([True, True]))
    assert result['status'] == 'match_found'
    assert result['selected']['id'] == 999


def test_tc_m02_missing_vote(ready_app):
    app, code = ready_app
    app.vote(code, 'Организатор', 4, True)
    with pytest.raises(ValueError, match='Ожидание оценок'):
        app.result(code)
    assert app.room(code)['status'] == 'active'


def test_tc_m03_no_match():
    result = find_match(2, variants([True, False]))
    assert result['status'] == 'no_match'
    assert result['selected'] is None


def test_tc_m04_roulette():
    data = variants([True, False]) + [{'id': 5, 'name': 'Ферма', 'description': '', 'votes': [False, False]}]
    result = choose_roulette(2, data, rng=random.Random(1))
    assert result['status'] == 'roulette'
    assert result['selected']['id'] == 4
    assert result['room_status'] == 'completed'


def test_tc_m05_roulette_with_match():
    with pytest.raises(ValueError, match='есть общее совпадение'):
        choose_roulette(2, variants([True, True]))


def test_tc_m06_invalid_vote(ready_app):
    app, code = ready_app
    with pytest.raises(ValueError, match='true или false'):
        app.vote(code, 'Организатор', 4, 'yes')
    assert code not in app.votes
