from lesson_08.yougile_api import YouGileApi

BASE_URL = "https://ru.yougile.com/"


# Позитивные тесты

def test_create_project(api_client):
    resp = api_client.create_project("Марафон желаний")
    assert resp.status_code == 201, resp.text
    assert "id" in resp.json()


def test_create_projects_with_unique_id(api_client):
    resp1 = api_client.create_project("Курс по инфоцыгансту")
    resp2 = api_client.create_project("(Не)оплата налогов")
    assert resp1.status_code == 201
    assert resp2.status_code == 201
    assert resp1.json()["id"] != resp2.json()["id"]


def test_get_project(api_client):
    create_resp = api_client.create_project("Успешный успех")
    project_id = create_resp.json()["id"]

    resp = api_client.get_project_by_id(project_id)
    assert resp.status_code == 200, resp.text
    assert resp.json()["id"] == project_id
    assert resp.json()["title"] == "Успешный успех"


def test_update_project(api_client):
    create_resp = api_client.create_project("Старая жизнь: новый взгляд")
    project_id = create_resp.json()["id"]

    resp = api_client.update_project(project_id, "Новая жизнь: опыт в помощь")
    assert resp.status_code == 200, resp.text

    check_resp = api_client.get_project_by_id(project_id)
    assert check_resp.json()["title"] == "Новая жизнь: опыт в помощь"


# Негативные тесты

def test_create_project_empty_title(api_client):
    resp = api_client.create_project("")
    assert resp.status_code in (400, 422), resp.text


def test_create_project_without_token():
    client = YouGileApi(BASE_URL, token="invalid_token")
    resp = client.create_project("Проект, который никогда не выйдет в свет")
    assert resp.status_code == 401, resp.text


def test_get_fake_project(api_client):
    resp = api_client.get_project_by_id("00000000-aaaa-bbbb-cccc-000000000000")
    assert resp.status_code == 404, resp.text


def test_update_fake_project(api_client):
    resp = api_client.update_project(
        "00000000-aaaa-bbbb-cccc-000000000000",
        "Попытка №2"
    )
    assert resp.status_code == 404, resp.text


def test_update_project_with_empty_title(api_client):
    create_resp = api_client.create_project("Принятый проект 'Мяу'")
    project_id = create_resp.json()["id"]

    resp = api_client.update_project(project_id, "")
    assert resp.status_code in (400, 422), resp.text
