import pytest
from page_objects.home_page import HomePage


def test_banner(get_browser, get_url):
    HomePage(get_browser).browser_start(get_url)
    element = HomePage(get_browser).find_banner()
    assert element is not None, "There is no such element"
    assert element.tag_name.lower() == "div", "Tag is different"
    assert element.get_attribute("class") == "carousel slide", "Class is different"


@pytest.mark.parametrize("name", ["iPhone 6", "MacBookAir"])
def test_banner_item_image(get_browser, get_url, name):
    HomePage(get_browser).browser_start(get_url)
    element = HomePage(get_browser).find_banner_img(name)
    assert element is not None, "There is no such element"
    assert element.tag_name.lower() == "img", "Tag is different"
    assert element.get_attribute("alt") == name, "Alt name is different"


@pytest.mark.parametrize(
    "product", ["MacBook", "iPhone", 'Apple Cinema 30"', "Canon EOS 5D"]
)
def test_products(get_browser, get_url, product):
    HomePage(get_browser).browser_start(get_url)
    elements = HomePage(get_browser).find_products(product)
    assert len(elements) > 0, "There is no products on the page"
    assert len(elements) == 4, "Different amount of products"
    assert len(list(filter(lambda x: x.text == product, elements))) > 0, (
        f"There is no such product as {product} on the page"
    )


def test_search(get_browser, get_url):
    HomePage(get_browser).browser_start(get_url)
    element = HomePage(get_browser).find_search()
    assert element is not None, "There is no such element on the page"
    assert element.get_attribute("name") == "search"


def test_empty_cart(get_browser, get_url):
    HomePage(get_browser).browser_start(get_url)
    HomePage(get_browser).click_cart()
    element = HomePage(get_browser).find_empty_cart_message()
    assert element is not None, "There is no such element on the page"
    assert element.text == "Your shopping cart is empty!", (
        "Wrong text for the empty cart"
    )
