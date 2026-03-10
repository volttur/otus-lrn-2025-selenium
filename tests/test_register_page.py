from selenium.webdriver.common.by import By


def test_register_page(get_browser, get_url):
    browser = get_browser
    url = get_url
    browser.get(f"{url}/index.php?route=account/register")
    input_first_name = browser.find_element(By.XPATH, "//input[@id='input-firstname']")
    input_last_name = browser.find_element(By.XPATH, "//input[@id='input-lastname']")
    input_email = browser.find_element(By.XPATH, "//input[@id='input-email']")
    input_password = browser.find_element(By.XPATH, "//input[@id='input-password']")
    input_agreement_checkbox = browser.find_element(By.XPATH, "//input[@name='agree']")
    assert input_first_name is not None, "There is no input for first name"
    assert input_last_name is not None, "There is no input for first name"
    assert input_email is not None, "There is no input for first name"
    assert input_password is not None, "There is no input for first name"
    assert input_agreement_checkbox is not None, "There is no input for first name"
