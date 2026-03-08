from page_objects.admin_page import AdminPage
from page_objects.home_page import HomePage
from page_objects.catalogue_page import CataloguePage

def test_login_admin(admin_login):
    browser = admin_login
    title = AdminPage(browser).wait_title('Dashboard', 4)
    url = AdminPage(browser).wait_url('dashboard', 4)
    assert title is not None, "Login unsuccessful. Bad title"
    assert url is not None, "Login unsuccessful. Bad url"


def test_cart_adding(get_browser, get_url):
    HomePage(get_browser).browser_start(get_url)
    HomePage(get_browser).click_add_to_cart_btn()
    HomePage(get_browser).click_alert_close_btn()
    item_in_cart = HomePage(get_browser).find_item_in_cart()
    print(item_in_cart.text)
    assert item_in_cart.text is not None, "No item in the cart"
    assert item_in_cart.text == "iPhone", "Wrong item in the cart"


def test_changing_currency_main_page(get_browser, get_url):
    HomePage(get_browser).browser_start(get_url)
    new_price = None
    old_price = HomePage(get_browser).find_old_price()
    HomePage(get_browser).click_currency_list()
    HomePage(get_browser).click_currency_btn()
    is_new_price = HomePage(get_browser).check_new_price()
    if is_new_price:
        new_price = HomePage(get_browser).find_new_price()
    assert old_price.text != new_price.text, "Same price for different currencies"
    assert "€" in new_price.text, "Wrong currency"


def test_changing_currency_catalogue_page(get_browser, get_url):
    CataloguePage(get_browser).browser_start(f"{get_url}/en-gb/catalog/laptop-notebook")
    new_price = None
    old_price = CataloguePage(get_browser).find_old_price()
    CataloguePage(get_browser).click_currency_list()
    CataloguePage(get_browser).click_currency_btn()
    is_new_price = CataloguePage(get_browser).check_new_price()
    if is_new_price:
        new_price = CataloguePage(get_browser).find_new_price()
    assert old_price.text != new_price.text, "Same price for different currencies"
    assert "€" in new_price.text, "Wrong currency"
