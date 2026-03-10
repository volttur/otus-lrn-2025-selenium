import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_banner(get_browser, get_url):
    url = get_url
    browser = get_browser
    browser.get(url)
    element = browser.find_element(By.XPATH, "//div[@id='carousel-banner-0']")
    assert element is not None, "There is no such element"
    assert element.tag_name.lower() == "div", "Tag is different"
    assert element.get_attribute("class") == "carousel slide", "Class is different"


@pytest.mark.parametrize("name", ["iPhone 6", "MacBookAir"])
def test_banner_item_image(get_browser, get_url, name):
    url = get_url
    browser = get_browser
    browser.get(url)
    element = WebDriverWait(browser, 5).until(
        EC.visibility_of_element_located(
            (
                By.XPATH,
                f"//div[@id='carousel-banner-0']//div[contains(@class, 'carousel-item')]//img[contains(@src, '{name.replace(' ', '')}')]",
            )
        )
    )
    assert element is not None, "There is no such element"
    assert element.tag_name.lower() == "img", "Tag is different"
    assert element.get_attribute("alt") == name, "Alt name is different"


@pytest.mark.parametrize(
    "product", ["MacBook", "iPhone", 'Apple Cinema 30"', "Canon EOS 5D"]
)
def test_products(get_browser, get_url, product):
    url = get_url
    browser = get_browser
    browser.get(url)
    elements = browser.find_elements(By.XPATH, "//div[@class='product-thumb']//h4/a")
    assert len(elements) > 0, "There is no products on the page"
    assert len(elements) == 4, "Different amount of products"
    assert len(list(filter(lambda x: x.text == product, elements))) > 0, (
        f"There is no such product as {product} on the page"
    )


def test_search(get_browser, get_url):
    url = get_url
    browser = get_browser
    browser.get(url)
    element = browser.find_element(
        By.CSS_SELECTOR, '#search input[placeholder="Search"]'
    )
    assert element is not None, "There is no such element on the page"
    assert element.get_attribute("name") == "search"


def test_empty_cart(get_browser, get_url):
    url = get_url
    browser = get_browser
    browser.get(url)
    cart = browser.find_element(By.XPATH, "//div[@id='header-cart']")
    cart.click()
    element = WebDriverWait(browser, 2).until(
        EC.visibility_of_element_located((By.XPATH, "//div[@id='header-cart']//li"))
    )
    assert element is not None, "There is no such element on the page"
    assert element.text == "Your shopping cart is empty!", (
        "Wrong text for the empty cart"
    )
