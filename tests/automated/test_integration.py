import pytest


@pytest.mark.integration
@pytest.mark.smoke
def test_tc_e01_cross_module(app):
    room = app.create("Организатор")
    code = room["room_code"]
    app.join(code, "Участник")
    app.set_preferences(code, "Организатор", "А", 55.834, 37.555, 800, ["агропарк"])
    assert app.recommend(code)["status"] == "waiting"
    app.set_preferences(code, "Участник", "Б", 55.834, 37.555, 500, ["агропарк"])
    rec = app.recommend(code)
    assert rec["effective_budget"] == 500
    assert [v["id"] for v in rec["recommendations"]] == [4]
    for user in room["participants"]:
        app.vote(code, user, 4, True)
    result = app.result(code)
    assert result["status"] == "match_found"
    assert result["selected"]["id"] == 4
    assert app.room(code)["status"] == "completed"
    assert app.room(code)["result"] == result
