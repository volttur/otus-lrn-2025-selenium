from page_objects.base_page import BasePage


class CataloguePage(BasePage):
    def click_comparing_btn(self):
        return self.click('a#compare-total')

    def find_comparing_btn(self):
        return self.find_element('a#compare-total')

    def find_product_cards(self):
        return self.find_elements('div.product-thumb')

    def find_categories(self):
        return self.find_elements('div#product-category a.list-group-item')

    def find_nothing_to_compare_message(self):
        return self.wait_visibility('div#product-compare div#content p')

    def find_continue_btn(self):
        return self.wait_visibility('div#product-compare div#content a')

    def find_old_price(self):
        return self.find_element('div.product-thumb span.price-new')

    def click_currency_list(self):
        return self.click_js('form#form-currency')

    def click_currency_btn(self):
        currency_btn = self.find_currency_btn()
        self.wait_enabled(currency_btn)
        return currency_btn.click()

    def find_currency_btn(self):
        return self.wait_visibility('form#form-currenct a[href="EUR"]')

    def check_new_price(self):
        return self.wait_text_presented("dev.product-thumb span.price-new", "€")

    def find_new_price(self):
        return self.find_element("div.product-thumb span.price-new")
