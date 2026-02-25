from pages.base_page import BasePage
import re

class Registration4(BasePage):
    def __init__(self, page):
        super().__init__(page)

        self.education_dropdown = page.locator("#dropdownEducation")
        self.education_dropdown_item = page.get_by_text("Вища", exact=True)
        self.workplace_dropdown = page.locator("#dropdownOccupation")
        self.workplace_dropdown_item = page.get_by_text("Студент", exact=True)
        self.monthly_income_field = page.locator("div").filter(has_text=re.compile(r"^Щомісячний дохідгрн$")).get_by_role("textbox")
        self.monthly_expenses_field = page.locator("div").filter(has_text=re.compile(r"^Щомісячні витратигрн$")).get_by_role("textbox")
        self.client_is_military_radio_button = page.get_by_text("Ні", exact=True)
        self.client_spouse_is_military_radio_button = page.get_by_text("Ні", exact=True)
        self.client_works_abroad_radio_button = page.get_by_text("Ні", exact=True)
        self.email_field = page.locator("#list")
        self.submit_button = page.get_by_role("button", name="Продовжити")

    def fill_information(self, monthly_income, monthly_expenses, email):
        self.education_dropdown.click()
        self.education_dropdown_item.click()
        self.workplace_dropdown.click()
        self.workplace_dropdown_item.click()
        self.monthly_income_field.fill(monthly_income)
        self.monthly_expenses_field.fill(monthly_expenses)
        self.client_is_military_radio_button.first.click()
        self.client_spouse_is_military_radio_button.nth(1).click()
        self.client_works_abroad_radio_button.nth(2).click()
        self.email_field.fill(email)
        self.submit_button.click()

