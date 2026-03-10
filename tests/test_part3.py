from page_objects.admin_page import AdminPage
from page_objects.home_page import HomePage
from page_objects.catalogue_page import CataloguePage
from page_objects.register_page import RegisterPage


def test_login_admin(admin_login):
    browser = admin_login
    title = AdminPage(browser).wait_title("Dashboard", 4)
    url = AdminPage(browser).wait_url("dashboard", 4)
    assert title is not None, "Login unsuccessful. Bad title"
    assert url is not None, "Login unsuccessful. Bad url"


def test_cart_adding(get_browser, get_url):
    HomePage(get_browser).browser_start(get_url)
    HomePage(get_browser).click_add_to_cart_btn()
    HomePage(get_browser).click_alert_close_btn()
    HomePage(get_browser).click_cart()
    item_in_cart = HomePage(get_browser).find_item_in_cart()
    assert item_in_cart.text is not None, "No item in the cart"
    assert item_in_cart.text == "iPhone", "Wrong item in the cart"


def test_changing_currency_main_page(get_browser, get_url):
    HomePage(get_browser).browser_start(get_url)
    new_price = None
    old_price = HomePage(get_browser).find_old_price()
    old_price = old_price.text
    HomePage(get_browser).click_currency_list()
    HomePage(get_browser).click_currency_btn()
    is_new_price = HomePage(get_browser).check_new_price()
    if is_new_price:
        new_price = HomePage(get_browser).find_new_price()
        new_price = new_price.text
    assert old_price != new_price, "Same price for different currencies"
    assert "€" in new_price, "Wrong currency"


def test_changing_currency_catalogue_page(get_browser, get_url):
    CataloguePage(get_browser).browser_start(f"{get_url}/en-gb/catalog/laptop-notebook")
    new_price = None
    old_price = CataloguePage(get_browser).find_old_price()
    old_price = old_price.text
    CataloguePage(get_browser).click_currency_list()
    CataloguePage(get_browser).click_currency_btn()
    is_new_price = CataloguePage(get_browser).check_new_price()
    if is_new_price:
        new_price = CataloguePage(get_browser).find_new_price()
        new_price = new_price.text
    assert old_price != new_price, "Same price for different currencies"
    assert "€" in new_price, "Wrong currency"


def test_add_product_admin(admin_login, delete_test_product):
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
    success_alert = AdminPage(browser).find_success_alert()
    assert success_alert.text == "Success: You have modified products!", (
        "There is no success alert on the page"
    )
    AdminPage(browser).click_close_alert()
    AdminPage(browser).click_product_menu()
    AdminPage(browser).set_filter_name()
    AdminPage(browser).click_filter_btn()
    AdminPage(browser).refresh_page()
    test_product = AdminPage(browser).find_test_product()
    assert test_product is not None, "There is no product there"
    assert "test" in test_product.text, "Name of the product is different"


def test_delete_product_admin(admin_login, add_test_product):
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
    AdminPage(browser).set_filter_name()
    AdminPage(browser).click_filter_btn()
    AdminPage(browser).refresh_page()
    no_result_message = AdminPage(browser).find_no_result_message()
    assert no_result_message is not None, "There is still a test  product there"
    assert no_result_message.text == "No results!", 'There is no "No results!" message'


def test_create_new_account(delete_test_account, get_browser, get_url):
    RegisterPage(get_browser).browser_start(get_url)
    RegisterPage(get_browser).click_my_account_list()
    RegisterPage(get_browser).click_register()
    RegisterPage(get_browser).set_first_name()
    RegisterPage(get_browser).set_last_name()
    RegisterPage(get_browser).set_email()
    RegisterPage(get_browser).set_password()
    RegisterPage(get_browser).click_checkbox_agreement()
    RegisterPage(get_browser).click_continue_btn()
    success_message = RegisterPage(get_browser).find_succsess_message()
    assert success_message is not None, "There is no success image there"
    assert success_message.text == "Your Account Has Been Created!", (
        "There is no succes header there"
    )
