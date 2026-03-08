from page_objects.base_page import BasePage


class RegisterPage(BasePage):
    def find_input_first_name(self):
        return self.find_element('input#input-firstname')

    def find_input_last_name(self):
        return self.find_element('input#input-lastname')

    def find_input_email(self):
        return self.find_element('input#input-email')

    def find_input_password(self):
        return self.find_element('input#input-password')

    def find_agreement_checkbox(self):
        return self.find_element('input[name="agree"]')
