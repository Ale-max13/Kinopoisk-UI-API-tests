import allure
import pytest
import requests

import config

SEARCH_URL = f"{config.BASE_URL}/movie/search"
TIMEOUT = 10


@pytest.mark.api
@allure.feature("API: Поиск фильмов")
@pytest.mark.parametrize("title", ["Оно", "Интерстеллар"])
def test_search_movie_by_title(api_headers, title):
    with allure.step(f"Отправить запрос на поиск фильма «{title}»"):
        response = requests.get(
            SEARCH_URL,
            headers=api_headers,
            params={"query": title},
            timeout=TIMEOUT,
        )

    with allure.step("Проверить статус-код 200"):
        assert response.status_code == 200

    with allure.step("Проверить, что в выдаче есть фильм с таким названием"):
        docs = response.json().get("docs", [])
        assert len(docs) > 0, "Поиск ничего не нашёл"
        names = [(doc.get("name") or "").lower() for doc in docs]
        assert any(title.lower() in name for name in names)


@pytest.mark.api
@allure.feature("API: Поиск фильмов")
def test_search_with_limit(api_headers):
    with allure.step("Отправить запрос с параметром limit=1"):
        response = requests.get(
            SEARCH_URL,
            headers=api_headers,
            params={"query": "Оно", "limit": 1},
            timeout=TIMEOUT,
        )

    with allure.step("Проверить статус-код и количество результатов"):
        assert response.status_code == 200
        assert len(response.json().get("docs", [])) == 1


@pytest.mark.api
@allure.feature("API: Поиск фильмов")
@pytest.mark.xfail(reason="Известный баг: на пустой query API отдаёт фильмы")
def test_search_empty_query(api_headers):
    with allure.step("Отправить запрос с пустым query"):
        response = requests.get(
            SEARCH_URL,
            headers=api_headers,
            params={"query": ""},
            timeout=TIMEOUT,
        )

    with allure.step("Проверить: 200 OK и пустой массив docs"):
        assert response.status_code == 200
        assert response.json().get("docs") == []


@pytest.mark.api
@allure.feature("API: Авторизация")
def test_search_with_invalid_token():
    with allure.step("Отправить запрос с неверным токеном"):
        response = requests.get(
            SEARCH_URL,
            headers={"X-API-KEY": "12345"},
            params={"query": "Оно"},
            timeout=TIMEOUT,
        )

    with allure.step("Проверить, что возвращается 401 Unauthorized"):
        assert response.status_code == 401
