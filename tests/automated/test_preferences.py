"""TC-P01–07, проверка сервиса предпочтений."""
import pytest
from modules.preference_settings.preferences import PreferenceService, PreferenceValidationError


def save(service, user='A', **kwargs):
    data = dict(room_id='R', user_id=user, address='Учебная точка', lat=55.834,
                lon=37.555, budget=500, categories=['агропарк'])
    data.update(kwargs)
    return service.validate_and_save(**data)


def test_tc_p01_min_budget():
    service = PreferenceService()
    save(service, 'A', budget=800)
    save(service, 'B')
    rec = service.build_recommendations('R', 2)
    assert rec['effective_budget'] == 500
    assert [v['id'] for v in rec['recommendations']] == [4]


@pytest.mark.parametrize('budget', [0, -1, float('nan'), float('inf')])
def test_tc_p02_invalid_budget(budget):
    service = PreferenceService()
    with pytest.raises(PreferenceValidationError, match='бюджет'):
        save(service, budget=budget)
    assert service.rooms_preferences == {}


def test_tc_p03_unknown_category():
    with pytest.raises(PreferenceValidationError, match='Неизвестные категории'):
        save(PreferenceService(), categories=['космос'])


def test_tc_p04_waiting():
    service = PreferenceService()
    save(service)
    assert service.build_recommendations('R', 2)['status'] == 'waiting'


@pytest.mark.parametrize('lat,valid', [(90, True), (90.01, False)])
def test_tc_p05_lat_boundary(lat, valid):
    service = PreferenceService()
    if valid:
        assert save(service, lat=lat)['status'] == 'saved'
    else:
        with pytest.raises(PreferenceValidationError, match='координаты'):
            save(service, lat=lat)


@pytest.mark.parametrize('budget,ids', [(400, [4]), (399, [])], ids=['TC-P06', 'TC-P07'])
def test_tc_p06_p07_price_edge(budget, ids):
    service = PreferenceService()
    save(service, 'A', budget=budget)
    save(service, 'B', budget=budget)
    result = service.build_recommendations('R', 2)
    assert [v['id'] for v in result['recommendations']] == ids
