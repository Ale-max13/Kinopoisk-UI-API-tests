import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

import config


@pytest.fixture(scope="session")
def browser():
    options = webdriver.ChromeOptions()
    if config.CHROME_BROWSER_PATH:
        options.binary_location = config.CHROME_BROWSER_PATH
    options.add_argument("--disable-logging")
    options.add_argument("--log-level=3")
    options.add_argument("--disable-blink-features=AutomationControlled")

    driver = webdriver.Chrome(options=options)
    driver.get(config.UI_URL)
    WebDriverWait(driver, 120).until(
        EC.presence_of_element_located(
            (By.CSS_SELECTOR, "input.kinopoisk-header-search-form-input__input"))
    )

    yield driver
    driver.quit()


@pytest.fixture
def api_headers():
    if not config.API_TOKEN:
        pytest.skip("API_TOKEN не задан в файле .env")
    return {"X-API-KEY": config.API_TOKEN}
