from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from page_objects.base_page import BasePage


class HomePage(BasePage):
    def find_banner(self):
        return self.find_element('div#carousel-banner-0')

    def find_banner_img(self, name):
        return self.wait_visibility(f'div#carousel-banner-0 div[class*="carousel-item"] img[src*={name.replace(" ", "")}]', time=10)

    def find_products(self, product):
        return self.find_elements('div.product-thumb h4 a')

    def find_search(self):
        return self.find_element('#search input[placeholder="Search"]')

    def click_cart(self):
        return self.click('div#header-cart')

    def find_empty_cart_message(self):
        return self.wait_visibility('div#header-cart li')

    def click_add_to_cart_btn(self):
        return self.click_js("//div[@class='product-thumb']//div[@class='description']//a[contains(text(), 'iPhone')]/../../..//button//i[contains(@class, 'shopping-cart')]/..", 'xpath', 5)

    def click_alert_close_btn(self):
        return self.click_js('div#alert button')

    def find_item_in_cart(self):
        return self.wait_visibility('a[href*="product/iphone"]', time=30)

    def find_old_price(self):
        return self.find_element("//div[@class='product-thumb']//h4//a[contains(text(), 'iPhone')]/../..//span[@class='price-new']", locator='xpath')

    def click_currency_list(self):
        return self.click('form#form-currency')

    def click_currency_btn(self):
        currency_btn = self.find_currency_btn()
        self.wait_enabled(currency_btn)
        return currency_btn.click()

    def find_currency_btn(self):
        return self.wait_visibility('form#form-currenct a[href="EUR"]')

    def check_new_price(self):
        return self.wait_text_presented("//div[@class='product-thumb']//h4//a[contains(text(), 'iPhone')]/../..//span[@class='price-new']", "€", locator='xpath')

    def find_new_price(self):
        return self.find_element("//div[@class='product-thumb']//h4//a[contains(text(), 'iPhone')]/../..//span[@class='price-new']", locator='xpath')
