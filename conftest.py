import pytest
from selenium import webdriver


def pytest_addoption(parser):
    parser.addoption(
        "--browser", action="store", default="chrome", help="Name of the browser (chrome, firefox, safari)", choices=("safari", "chrome", "firefox")
    )
    parser.addoption(
        "--url", action="store", default="", help="Choose url to get to"
    )


@pytest.fixture
def get_browser(request):
    browser = request.config.getoption("--browser")

    if browser == "chrome":
        driver = webdriver.Chrome()
    elif browser == "firefox":
        driver = webdriver.Firefox()
    elif browser == "safari":
        driver = webdriver.Safari()
    else:
        return False

    yield driver

    driver.quit()
