from page_objects.base_page import BasePage


class AdminPage(BasePage):
    def find_total_orders(self):
        return self.wait_visibility(
            "//div[@class='tile-heading' and contains(text(), 'Total Orders')]",
            locator="xpath",
            time=5,
        )

    def find_glob_map(self):
        return self.wait_visibility("div#vmap", time=5)

    def find_chart(self):
        return self.wait_visibility("div#chart-sale", time=5)

    def find_menu(self):
        return self.wait_visibility("ul#menu", time=5)

    def click_profile_menu(self):
        return self.click("li#nav-profile", time=5)

    def find_your_profile_btn(self):
        return self.wait_visibility('li#nav-profile li a[href*="route=user/profile"]')

    def click_catalogue(self):
        return self.click("li#menu-catalog")

    def click_product_menu(self):
        return self.click('li a[href*="route=catalog/product"]')

    def click_add_new_btn(self):
        return self.click_js("div.float-end a")

    def set_product_name(self):
        self.set_field("input#input-name-1", "test")

    def set_meta_tag(self):
        self.set_field("input#input-meta-title-1", "test")

    def click_data_tab(self):
        return self.click('a[href="#tab-data"]')

    def set_model(self):
        self.set_field("input#input-model", "test")

    def click_seo_tab(self):
        return self.click('a[href="#tab-seo"]')

    def set_keyword(self):
        self.set_field("input#input-keyword-0-1", "test")

    def click_save_new_product(self):
        return self.click("div.float-end button")

    def set_filter_name(self):
        self.set_field("input#input-name", "test")

    def click_filter_btn(self):
        return self.click_js_wait_enabled("button#button-filter")

    def find_test_product(self):
        return self.wait_visibility("div#product tbody td.text-start")

    def find_success_alert(self):
        return self.wait_visibility("div#alert div.alert-success")

    def click_close_alert(self):
        return self.click_js("div#alert button")

    def click_product_checkbox(self):
        return self.click('div.table-responsive tbody input[type="checkbox"]')

    def click_delete_btn(self):
        return self.click("div.float-end button.btn-danger")

    def find_no_result_message(self):
        return self.wait_visibility("div#product div.table-responsive tbody td")

    def click_customers(self):
        return self.click("li#menu-customer")

    def click_customers_menu(self):
        return self.click('li a[href*="route=customer"]')

    def click_customer_checkbox(self):
        return self.click('div.table-responsive tbody input[type="checkbox"]')
