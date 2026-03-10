from page_objects.base_page import BasePage


class ProductPage(BasePage):
    def find_title(self):
        return self.find_element("div#content div.col-sm h1")

    def find_cost(self):
        return self.find_element("div#content span.price-new")

    def find_add_to_cart_btn(self):
        return self.find_element("button#button-cart")

    def click_review_tab(self):
        return self.click_js('li a[href="#tab-review"]')

    def find_continue_review_btn(self):
        return self.wait_visibility("button#button-review")

    def find_product_imgs(self):
        return self.find_elements(
            'div.image.magnific-popup img[class*="img-thumbnail"]'
        )
