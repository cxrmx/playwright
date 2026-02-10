from .base_page import BasePage

class LoginPage(BasePage):
    def __init__(self, page):
        super().__init__(page)

        self.phone_field = page.get_by_role("textbox", name="(066) 123 45")
        self.continue_button = page.get_by_role("button", name="Продовжити")
        self.otp_field = page.get_by_role("textbox");
        self.long_loan_button = page.get_by_role("button", name="Потужний 💪")

    def login(self, phone, otp):
        self.phone_field.fill(phone)
        self.continue_button.click()
        self.otp_field.fill(otp)
        self.continue_button.click()

