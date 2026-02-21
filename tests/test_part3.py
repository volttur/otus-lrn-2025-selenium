from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_login_admin(admin_login):
    browser = admin_login
    title = WebDriverWait(browser, 4).until(EC.title_is("Dashboard"))
    url = WebDriverWait(browser, 4).until(EC.url_contains("dashboard"))
    assert title is not None, "Login unsuccessful. Bad title"
    assert url is not None, "Login unsuccessful. Bad url"


def test_cart_adding(get_browser, get_url):
    browser = get_browser
    url = get_url
    browser.get(url)
    add_to_cart_btn = WebDriverWait(browser, 5).until(
        EC.element_to_be_clickable(
            (
                By.XPATH,
                "//div[@class='product-thumb']//div[@class='description']//a[contains(text(), 'iPhone')]/../../..//button//i[contains(@class, 'shopping-cart')]/..",
            )
        )
    )
    browser.execute_script("arguments[0].click();", add_to_cart_btn)
    alert_close_btn = WebDriverWait(browser, 10).until(
        EC.visibility_of_element_located((By.XPATH, "//div[@id='alert']//button"))
    )
    alert_close_btn.click()
    cart = WebDriverWait(browser, 4).until(
        EC.element_to_be_clickable((By.XPATH, "//div[@id='header-cart']//button"))
    )
    browser.execute_script("arguments[0].click();", cart)
    item_in_cart = (
        WebDriverWait(browser, 4)
        .until(
            EC.visibility_of_element_located(
                (By.XPATH, "//a[contains(text(), 'iPhone')]")
            )
        )
        .text
    )
    assert item_in_cart is not None, "No item in the cart"
    assert item_in_cart == "iPhone", "Wrong item in the cart"


def test_changing_currency_main_page(get_browser, get_url):
    browser = get_browser
    url = get_url
    browser.get(url)
    new_price = None
    old_price = browser.find_element(
        By.XPATH,
        "//div[@class='product-thumb']//h4//a[contains(text(), 'iPhone')]/../..//span[@class='price-new']",
    ).text
    currency_list = WebDriverWait(browser, 5).until(
        EC.visibility_of_element_located((By.XPATH, "//form[@id='form-currency']"))
    )
    currency_list.click()
    currency_btn = WebDriverWait(browser, 5).until(
        EC.visibility_of_element_located(
            (By.XPATH, "//form[@id='form-currency']//a[@href='EUR']")
        )
    )
    WebDriverWait(browser, 5).until(lambda _: currency_btn.is_enabled())
    currency_btn.click()
    is_new_price = WebDriverWait(browser, 5).until(
        EC.text_to_be_present_in_element(
            (
                By.XPATH,
                "//div[@class='product-thumb']//h4//a[contains(text(), 'iPhone')]/../..//span[@class='price-new']",
            ),
            "€",
        )
    )
    if is_new_price:
        new_price = browser.find_element(
            By.XPATH,
            "//div[@class='product-thumb']//h4//a[contains(text(), 'iPhone')]/../..//span[@class='price-new']",
        )
    assert old_price != new_price.text, "Same price for different currencies"
    assert "€" in new_price.text, "Wrong currency"


def test_changing_currency_catalogue_page(get_browser, get_url):
    browser = get_browser
    url = get_url
    browser.get(f"{url}/en-gb/catalog/laptop-notebook")
    new_price = None
    old_price = browser.find_element(
        By.XPATH, "//div[@class='product-thumb']//span[@class='price-new']"
    ).text
    currency_list = WebDriverWait(browser, 5).until(
        EC.visibility_of_element_located((By.XPATH, "//form[@id='form-currency']"))
    )
    currency_list.click()
    currency_btn = WebDriverWait(browser, 5).until(
        EC.visibility_of_element_located(
            (By.XPATH, "//form[@id='form-currency']//a[@href='EUR']")
        )
    )
    WebDriverWait(browser, 5).until(lambda _: currency_btn.is_enabled())
    currency_btn.click()
    is_new_price = WebDriverWait(browser, 5).until(
        EC.text_to_be_present_in_element(
            (By.XPATH, "//div[@class='product-thumb']//span[@class='price-new']"), "€"
        )
    )
    if is_new_price:
        new_price = browser.find_element(
            By.XPATH, "//div[@class='product-thumb']//span[@class='price-new']"
        )
    assert old_price != new_price.text, "Same price for different currencies"
    assert "€" in new_price.text, "Wrong currency"
