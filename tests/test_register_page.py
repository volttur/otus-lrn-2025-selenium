from page_objects.register_page import RegisterPage


def test_register_page(get_browser, get_url):
    RegisterPage(get_browser).browser_start(
        f"{get_url}/index.php?route=account/register"
    )
    input_first_name = RegisterPage(get_browser).find_input_first_name()
    input_last_name = RegisterPage(get_browser).find_input_last_name()
    input_email = RegisterPage(get_browser).find_input_email()
    input_password = RegisterPage(get_browser).find_input_password()
    input_agreement_checkbox = RegisterPage(get_browser).find_agreement_checkbox()
    assert input_first_name is not None, "There is no input for first name"
    assert input_last_name is not None, "There is no input for first name"
    assert input_email is not None, "There is no input for first name"
    assert input_password is not None, "There is no input for first name"
    assert input_agreement_checkbox is not None, "There is no input for first name"
