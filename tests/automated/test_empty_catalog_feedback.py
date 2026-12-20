"""Дополнительные проверки альтернативного потока UC-03: пустой каталог."""


def save(app, code, user, budget):
    app.set_preferences(code, user, 'Учебная точка', 55.834, 37.555, budget, ['агропарк'])


def test_empty_catalog_suggests_retry(app):
    code = app.create('А')['room_code']
    app.join(code, 'Б')
    save(app, code, 'А', 399)
    save(app, code, 'Б', 399)
    result = app.recommend(code)
    assert result['recommendations'] == []
    assert 'Измените бюджет или категории' in result['message']
    assert code not in app.catalogs


def test_empty_catalog_can_be_recalculated(app):
    code = app.create('А')['room_code']
    app.join(code, 'Б')
    for user in ('А', 'Б'):
        save(app, code, user, 399)
    assert app.recommend(code)['recommendations'] == []
    for user in ('А', 'Б'):
        save(app, code, user, 400)
    result = app.recommend(code)
    assert [v['id'] for v in result['recommendations']] == [4]
    assert 'message' not in result
    assert code in app.catalogs


def test_not_all_participants_finished(app):
    code = app.create('А')['room_code']
    app.join(code, 'Б')
    save(app, code, 'А', 400)
    result = app.recommend(code)
    assert result['status'] == 'waiting'
    assert 'Измените бюджет' not in result.get('message', '')
