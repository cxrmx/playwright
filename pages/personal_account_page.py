from pages.base_page import BasePage

class PersonalAccountPage(BasePage):
    def __init__(self, page):
        super().__init__(page)

        self.personal_account_title = page.locator("app-menu").get_by_text("Особистий кабінет")

        # Уточнить у Андрея на счёт того как подтянуть кнопки выбора суммы и срока кредита (также на этапе подписания паспорта)

        self.get_money_button = page.get_by_role("button", name="ОТРИМАТИ ГРОШІ")
        self.loan_request_button = page.get_by_role("button", name="ПОДАТИ ЗАЯВКУ")
        self.passport_agree_button = page.get_by_role("button", name="ПОГОДЖУЮСЬ")
        self.sign_passport_button = page.get_by_role("button", name="Підписати паспорт")
        self.loan_agreement_code_field = page.get_by_role("textbox", name="Код")
        self.loan_agreement_submit_button = page.get_by_role("button", name="Підписати договір")
        self.loan_close_button = page.get_by_role("button", name="Погасити")
        self.card_name_and_lastname_field = page.get_by_role("textbox", name="Прізвище та ім’я")
        self.card_cvv_field = page.get_by_role("textbox", name="***")
        self.card_approve_transaction_button = page.locator(".data-submit")
        self.back_to_personal_account_button = page.get_by_role("link", name="На головну")

    def apply_loan_request(self):
        self.get_money_button.click()
        self.loan_request_button.click()

    def sign_passport(self):
        self.passport_agree_button.click()
        self.sign_passport_button.click()

    def sign_loan_agreement(self):
        self.loan_agreement_code_field.fill("f11111")
        self.loan_agreement_submit_button.click()

    def close_loan(self):
        self.loan_close_button.click()
        self.card_name_and_lastname_field.fill("test")
        self.card_cvv_field.fill("123")
        self.card_approve_transaction_button.click()
        self.back_to_personal_account_button.click()

    # def get_loan(self):
    #     self.get_money_button.click()
    #     self.loan_request_button.click()
    #     self.passport_agree_button.click()
    #     self.sign_passport_button.click()
    #     self.loan_agreement_code_field.fill("f11111")
    #     self.loan_agreement_submit_button.click()
    #     self.loan_close_button.click()
    #     self.card_name_and_lastname_field.fill("test")
    #     self.card_cvv_field.fill("123")
    #     self.back_to_personal_account_button.click()

    def get_personal_account_title(self):
        return self.personal_account_title.inner_text()

    