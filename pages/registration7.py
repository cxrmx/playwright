from pages.base_page import BasePage
import re

class Registration7(BasePage):
    def __init__(self, page):
        super().__init__(page)

        self.slider = page.get_by_role("article").locator("div").filter(has_text="Сума кредитуСума кредиту1000").locator("p-slider span").nth(1)
        self.get_loan_button = page.get_by_role("button", name="ОТРИМАТИ ГРОШІ")
        self.request_loan_button = page.get_by_role("button", name="ПОДАТИ ЗАЯВКУ")
        self.add_card_button = page.get_by_role("button", name="Додати картку")
        self.card_number_field = page.get_by_text("Номер картки")
        self.card_expiry_date_field = page.get_by_text("ММ/РР")
        self.card_cvv_field = page.get_by_text("CVV")
        self.add_card_button = page.get_by_role("button", name="Додати")
        self.submit_button = page.get_by_role("button", name="Підтвердити")

    def apply_loan_request(self):
        self.get_loan_button.click()
        self.request_loan_button.click()
        self.add_card_button.click()

    def add_card(self, card_number, expiry_date, cvv):
        self.card_number_field.fill(card_number)
        self.card_expiry_date_field.fill(expiry_date)
        self.card_cvv_field.fill(cvv)
        self.add_card_button.click()
        self.submit_button.click()
        self.page.wait_for_timeout(30000)