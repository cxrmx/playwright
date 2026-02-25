from pages.base_page import BasePage
import re

class Registration1_6(BasePage):
    def __init__(self, page):
        super().__init__(page)

        self.otp_field = page.get_by_role("textbox", name="_ _ _ _")

        self.continue_button = page.get_by_role("button", name="Продовжити")

    def fill_information(self, otp):
        self.otp_field.fill(otp)
        self.continue_button.click()