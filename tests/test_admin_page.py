from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_admin_page(admin_login):
    browser = admin_login
    total_orders = WebDriverWait(browser, 5).until(
        EC.visibility_of_element_located(
            (
                By.XPATH,
                "//div[@class='tile-heading' and contains(text(), 'Total Orders')]",
            )
        )
    )
    glob_map = WebDriverWait(browser, 5).until(
        EC.visibility_of_element_located((By.XPATH, "//div[@id='vmap']"))
    )
    chart = WebDriverWait(browser, 5).until(
        EC.visibility_of_element_located((By.XPATH, "//div[@id='chart-sale']"))
    )
    menu = WebDriverWait(browser, 5).until(
        EC.visibility_of_element_located((By.XPATH, "//ul[@id='menu']"))
    )
    profile_menu = WebDriverWait(browser, 5).until(
        EC.visibility_of_element_located((By.XPATH, "//li[@id='nav-profile']"))
    )
    profile_menu.click()
    your_profile_btn = WebDriverWait(browser, 5).until(
        EC.visibility_of_element_located(
            (
                By.XPATH,
                "//li[@id='nav-profile']//li//a[contains(text(), 'Your Profile')]",
            )
        )
    )
    assert total_orders is not None, "There is no Total Orders element"
    assert glob_map is not None, "There is no Map element"
    assert chart is not None, "There is no Chart element"
    assert menu is not None, "There is no Menu element"
    assert your_profile_btn is not None, "There is no Your Profile button"
