import pytest
from page_objects.admin_page import AdminPage
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        action="store",
        default="chrome",
        help="Name of the browser (chrome, firefox, safari)",
        choices=("safari", "chrome", "firefox"),
    )
    parser.addoption("--url", action="store", default="", help="Choose url to get to")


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


@pytest.fixture
def get_url(request):
    return request.config.getoption("--url")


@pytest.fixture
def admin_login(get_browser, get_url):
    browser = get_browser
    url = get_url
    browser.get(f"{url}/administration")

    input_login = browser.find_element(By.XPATH, "//input[@id='input-username']")
    input_login.send_keys("user")
    input_psswd = browser.find_element(By.XPATH, "//input[@id='input-password']")
    input_psswd.send_keys("bitnami")
    login_btn = browser.find_element(
        By.XPATH, "//button[contains(@class, 'btn-primary')]"
    )
    login_btn.click()

    yield (browser)

    logout_btn = WebDriverWait(browser, 5).until(
        EC.visibility_of_element_located((By.XPATH, "//li[@id='nav-logout']"))
    )
    logout_btn.click()


@pytest.fixture
def delete_test_product(admin_login):
    yield

    browser = admin_login

    AdminPage(browser).click_catalogue()
    AdminPage(browser).click_product_menu()
    AdminPage(browser).set_filter_name()
    AdminPage(browser).click_filter_btn()
    AdminPage(browser).refresh_page()
    AdminPage(browser).click_product_checkbox()
    AdminPage(browser).click_delete_btn()
    AdminPage(browser).accept_alert()
    AdminPage(browser).refresh_page()


@pytest.fixture
def add_test_product(admin_login):
    browser = admin_login

    AdminPage(browser).click_catalogue()
    AdminPage(browser).click_product_menu()
    AdminPage(browser).click_add_new_btn()
    AdminPage(browser).set_product_name()
    AdminPage(browser).set_meta_tag()
    AdminPage(browser).click_data_tab()
    AdminPage(browser).set_model()
    AdminPage(browser).click_seo_tab()
    AdminPage(browser).set_keyword()
    AdminPage(browser).click_save_new_product()
    AdminPage(browser).click_close_alert()
    return


@pytest.fixture
def delete_test_account(admin_login, get_url):
    yield
    browser = admin_login

    url = get_url
    browser.get(f"{url}/administration")

    input_login = browser.find_element(By.XPATH, "//input[@id='input-username']")
    input_login.send_keys("user")
    input_psswd = browser.find_element(By.XPATH, "//input[@id='input-password']")
    input_psswd.send_keys("bitnami")
    login_btn = browser.find_element(
        By.XPATH, "//button[contains(@class, 'btn-primary')]"
    )
    login_btn.click()

    AdminPage(browser).click_customers()
    AdminPage(browser).click_customers_menu()
    AdminPage(browser).set_filter_name()
    AdminPage(browser).click_filter_btn()
    AdminPage(browser).refresh_page()
    AdminPage(browser).click_customer_checkbox()
    AdminPage(browser).click_delete_btn()
    AdminPage(browser).accept_alert()
    AdminPage(browser).refresh_page()
