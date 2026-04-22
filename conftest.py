import pytest

from selenium import webdriver
from selenium.webdriver.firefox.options import Options as FFOptions
from selenium.webdriver.firefox.service import Service as FFService
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.chrome.options import Options as ChromeOptions


def pytest_addoption(parser):
    parser.addoption("--browser")
    parser.addoption("--headless", action="store_true")


@pytest.fixture()
def browser(request):
    browser_name = request.config.getoption("browser")
    headless = request.config.getoption("headless")

    driver = None

    if browser_name == "chrome":
        option = ChromeOptions()
        if headless:
            option.add_argument("--headless")
        driver = webdriver.Chrome(options=option)
    elif browser_name == "edge":
        driver = webdriver.Edge()
    elif browser_name == "safari":
        driver = webdriver.Edge()
    elif browser_name == "ff":
        option = FFOptions()
        if headless:
            option.add_argument("--headless")
        service = FFService(executable_path="/snap/bin/geckodriver")
        driver = webdriver.Firefox(options=option, service=service)
    elif browser_name == "ya":
        option = ChromeOptions()
        if headless:
            option.add_argument("--headless")
        option.binary_location = "/usr/bin/yandex-browser"
        service = ChromeService(
            executable_path="/home/mikhail/Downloads/drivers/yandexdriver"
        )
        driver = webdriver.Chrome(service=service, options=option)
    else:
        raise ValueError(f"Browser {browser_name} is not suported")

    yield driver

    driver.quit()
