from page_objects.admin_page import AdminPage


def test_admin_page(admin_login):
    browser = admin_login
    total_orders = AdminPage(browser).find_total_orders()
    glob_map = AdminPage(browser).find_glob_map()
    chart = AdminPage(browser).find_chart()
    menu = AdminPage(browser).find_menu()
    AdminPage(browser).click_profile_menu()
    your_profile_btn = AdminPage(browser).find_your_profile_btn()
    assert total_orders is not None, "There is no Total Orders element"
    assert glob_map is not None, "There is no Map element"
    assert chart is not None, "There is no Chart element"
    assert menu is not None, "There is no Menu element"
    assert your_profile_btn is not None, "There is no Your Profile button"
