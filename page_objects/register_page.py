from page_objects.base_page import BasePage


class RegisterPage(BasePage):
    def find_input_first_name(self):
        return self.find_element("input#input-firstname")

    def find_input_last_name(self):
        return self.find_element("input#input-lastname")

    def find_input_email(self):
        return self.find_element("input#input-email")

    def find_input_password(self):
        return self.find_element("input#input-password")

    def find_agreement_checkbox(self):
        return self.find_element('input[name="agree"]')

    def click_my_account_list(self):
        return self.click("nav#top div.float-end div.dropdown")

    def click_register(self):
        return self.click('nav#top div.float-end div.dropdown a[href*="/register"]')

    def set_first_name(self):
        return self.set_field("input#input-firstname", "test")

    def set_last_name(self):
        return self.set_field("input#input-lastname", "test")

    def set_email(self):
        return self.set_field("input#input-email", "test@test.test")

    def set_password(self):
        return self.set_field("input#input-password", "test")

    def click_checkbox_agreement(self):
        return self.click_js(
            'div.text-end div.form-switch.form-check input[name="agree"]'
        )

    def click_continue_btn(self):
        return self.click_js_wait_enabled("div#content div.text-end button")

    def find_succsess_message(self):
        return self.wait_visibility("div#common-success div#content h1")
