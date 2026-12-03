import allure
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

import config

WAIT = 30
SEARCH_INPUT = (By.CSS_SELECTOR, "input.kinopoisk-header-search-form-input__input")
FILM_LINK = (By.CSS_SELECTOR, "a[href*='/film/']")
LOGIN_BUTTON = (By.XPATH, "//button[contains(., 'Войти')]")


def wait_for(browser, locator):
    return WebDriverWait(browser, WAIT).until(EC.visibility_of_element_located(locator))


@pytest.mark.ui
@allure.feature("UI")
@allure.story("Главная страница")
def test_main_page_title(browser):
    with allure.step("Открыть главную страницу Кинопоиска"):
        browser.get(config.UI_URL)

    with allure.step("Проверить заголовок вкладки"):
        assert "Кинопоиск" in browser.title


@pytest.mark.ui
@allure.feature("UI")
@allure.story("Поиск")
def test_search_bar_is_displayed(browser):
    with allure.step("Открыть главную страницу Кинопоиска"):
        browser.get(config.UI_URL)

    with allure.step("Проверить, что строка поиска видна"):
        assert wait_for(browser, SEARCH_INPUT).is_displayed()


@pytest.mark.ui
@allure.feature("UI")
@allure.story("Поиск")
def test_search_shows_film_in_results(browser):
    with allure.step("Открыть главную страницу Кинопоиска"):
        browser.get(config.UI_URL)

    with allure.step("Ввести «Оно» в поиск и нажать Enter"):
        wait_for(browser, SEARCH_INPUT).send_keys("Оно", Keys.ENTER)

    with allure.step("Проверить, что в результатах есть ссылка на фильм"):
        assert wait_for(browser, FILM_LINK).is_displayed()


@pytest.mark.ui
@allure.feature("UI")
@allure.story("Популярные фильмы")
def test_popular_movies_page(browser):
    with allure.step("Открыть страницу популярных фильмов"):
        browser.get(config.UI_URL + "lists/movies/popular/")

    with allure.step("Проверить, что на странице есть фильмы"):
        assert wait_for(browser, FILM_LINK).is_displayed()


@pytest.mark.ui
@allure.feature("UI")
@allure.story("Кнопка входа")
def test_login_button_is_displayed(browser):
    with allure.step("Открыть главную страницу Кинопоиска"):
        browser.get(config.UI_URL)

    with allure.step("Проверить, что кнопка «Войти» видна"):
        assert wait_for(browser, LOGIN_BUTTON).is_displayed()
