
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


@pytest.fixture
def driver():
    options = Options()
    options.add_argument("--start-maximized")
    options.add_argument("--disable-notifications")

    navegador = webdriver.Chrome(options=options)
    navegador.implicitly_wait(5)

    yield navegador

    navegador.quit()


@pytest.fixture
def base_url():
    return "http://127.0.0.1:5000"
