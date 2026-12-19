import pytest
from projects.src.app import MeetMeApp


@pytest.fixture
def app():
    return MeetMeApp()


@pytest.fixture
def ready_app(app):
    code = app.create("Организатор")["room_code"]
    app.join(code, "Участник")
    for user, budget in [("Организатор", 800), ("Участник", 500)]:
        app.set_preferences(code, user, "Учебная точка", 55.834, 37.555,
                            budget, ["агропарк"])
    app.recommend(code)
    return app, code
