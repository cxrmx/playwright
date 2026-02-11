from pages.base_page import BasePage

class AddEasypayCard(BasePage):
    def __init__(self, page):
        super().__init__(page)

        self.card_number_field = page.get_by_text("Номер картки")
        self.card_date_expiration_field = page.get_by_text("ММ/РР")
        self.card_cvv_field = page.get_by_text("CVV")
        self.add_card_button = page.get_by_role("button", name="Додати")
        self.confirm_button = page.get_by_role("button", name="Підтвердити")

    def add_new_card(self, card_number, card_date_expiration, card_cvv):
        self.card_cvv_field.fill(card_number)
        self.card_date_expiration_field.fill(card_date_expiration)
        self.card_cvv_field.fill(card_cvv)
        self.add_card_button.click()
        self.confirm_button.click()