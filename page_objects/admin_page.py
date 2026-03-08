from page_objects.base_page import BasePage


class AdminPage(BasePage):
    def find_total_orders(self):
        return self.wait_visibility("//div[@class='tile-heading' and contains(text(), 'Total Orders')]", locator='xpath', time=5)

    def find_glob_map(self):
        return self.wait_visibility('div#vmap', time=5)

    def find_chart(self):
        return self.wait_visibility('div#chart-sale', time=5)

    def find_menu(self):
        return self.wait_visibility('ul#menu', time=5)

    def click_profile_menu(self):
        return self.click('li#nav-profile', time=5)

    def find_your_profile_btn(self):
        return self.wait_visibility('li#nav-profile li a[href*="route=user/profile"]')
