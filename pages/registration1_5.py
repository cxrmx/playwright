from pages.base_page import BasePage
import re

class Registration1_5(BasePage):
    def __init__(self, page):
        super().__init__(page)

        self.lastname = page.locator('input[formcontrolname="lastName"]')
        self.name = page.locator('input[formcontrolname="firstName"]')
        self.surname = page.locator('input[formcontrolname="fathersName"]')

        self.dob_day = page.locator('input[name="dobDay"]')
        self.dob_month = page.locator('input[name="dobMonth"]')
        self.dob_year = page.locator('input[name="dobYear"]')

        self.submit_button = page.get_by_role("button", name="Зареєструватись")

    def fill_information(self, lastname, name, surname, dob_day, dob_month, dob_year):
        self.lastname.fill(lastname)
        self.name.fill(name)
        self.surname.fill(surname)
        self.dob_day.fill(dob_day)
        self.dob_month.fill(dob_month)
        self.dob_year.fill(dob_year)
        self.submit_button.click()