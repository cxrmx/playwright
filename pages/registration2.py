from pages.base_page import BasePage
from pages.inn_generator import InnGenerator
import re

class Registration2(BasePage):
    def __init__(self, page):
        super().__init__(page)

        self.passport_series_field = page.locator("div").filter(has_text=re.compile(r"^Серія та номер паспорту$")).locator("input[type=\"text\"]")
        self.passport_number_field = page.locator("div").filter(has_text=re.compile(r"^Серія та номер паспорту$")).locator("input[type=\"tel\"]")
        self.passport_issued_by_field = page.locator("div").filter(has_text=re.compile(r"^Ким виданий$")).get_by_role("textbox")
        self.date_of_issue_field = page.get_by_role("textbox", name="Число")
        self.month_of_issue_field = page.get_by_role("textbox", name="Місяць")
        self.year_of_issue_field = page.get_by_role("textbox", name="Рік")
        self.inn_field = page.get_by_role("textbox", name="XXXXXXXXXX")
        self.submit_button = page.get_by_role("button", name="Продовжити")

    def fill_information(self, passport_series, passport_number, passport_issued_by, date_of_issue, month_of_issue, year_of_issue, dob_date):
        self.passport_series_field.fill(passport_series)
        self.passport_number_field.fill(passport_number)
        self.passport_issued_by_field.fill(passport_issued_by)
        self.date_of_issue_field.fill(date_of_issue)
        self.month_of_issue_field.fill(month_of_issue)
        self.year_of_issue_field.fill(year_of_issue)
        inn = InnGenerator(self.page).get_inn(dob_date)
        self.inn_field.fill(inn)
        self.submit_button.click()