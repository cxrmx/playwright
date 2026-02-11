from pages.base_page import BasePage

class Registration7(BasePage):
    def __init__(self, page):
        super().__init__(page)

        self.slider = page.get_by_role("article").locator("div").filter(has_text="Сума кредитуСума кредиту1000").locator("p-slider span").nth(1).click()
        self.get_loan_button = page.get_by_role("button", name="ОТРИМАТИ ГРОШІ")
        self.request_loan_button = page.get_by_role("button", name="ПОДАТИ ЗАЯВКУ")
        self.add_card_button = page.get_by_role("button", name="Додати картку")

    def apply_loan_request(self):
        self.get_loan_button.click()
        self.request_loan_button.click()
        self.add_card_button.click()