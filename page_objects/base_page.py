from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    TIME = 3
    LOCATOR = By.CSS_SELECTOR

    def __init__(self, browser):
        self.browser = browser

    def wait_visibility(self, path, locator=LOCATOR, time=TIME):
        return WebDriverWait(self.browser, time).until(
            EC.visibility_of_element_located((locator, path))
        )

    def wait_clickable(self, path, locator=LOCATOR, time=TIME):
        return WebDriverWait(self.browser, time).until(
            EC.element_to_be_clickable((locator, path))
        )

    def wait_title(self, title, time=TIME):
        return WebDriverWait(self.browser, time).until(EC.title_is(title))

    def wait_url(self, url, time=TIME):
        return WebDriverWait(self.browser, time).until(EC.url_contains(url))

    def find_element(self, path, locator=LOCATOR):
        return self.browser.find_element(locator, path)

    def find_elements(self, path, locator=LOCATOR):
        return self.browser.find_elements(locator, path)

    def click(self, path, locator=LOCATOR, time=TIME):
        return self.wait_visibility(path, locator, time).click()

    def click_js(self, path, locator=LOCATOR, time=TIME):
        element = self.wait_visibility(path, locator, time)
        self.browser.execute_script("arguments[0].click();", element)
        return self.browser

    def click_js_wait_enabled(self, path, locator=LOCATOR, time=TIME):
        element = self.wait_visibility(path, locator, time)
        self.wait_enabled(element)
        self.browser.execute_script("arguments[0].click();", element)
        return self.browser

    def browser_start(self, url):
        self.browser.get(url)

    def wait_enabled(self, obj, time=TIME):
        return WebDriverWait(self.browser, time).until(lambda _: obj.is_enabled())

    def wait_text_presented(self, path, text, locator=LOCATOR, time=TIME):
        return WebDriverWait(self.browser, time).until(
            EC.text_to_be_present_in_element((locator, path), text)
        )

    def set_field(self, path, text, locator=LOCATOR, time=TIME):
        element = self.wait_visibility(path)
        element.send_keys(text)

    def refresh_page(self):
        self.browser.refresh()

    def wait_alert(self, time=TIME):
        return WebDriverWait(self.browser, time).until(EC.alert_is_present())

    def accept_alert(self, time=TIME):
        element = self.wait_alert(time)
        element.accept()
        return self.browser
