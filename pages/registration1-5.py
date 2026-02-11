from pages.base_page import BasePage

class Registration1_5(BasePage):
    def __init__(self, page):
        super().__init__(page)

        self.lastname = page.locator("div").filter(has_text=re.compile(r"^Прізвище$")).get_by_role("textbox")
        self.name = page.locator("div").filter(has_text=re.compile(r"^Ім’я$")).get_by_role("textbox")
        self.surname = page.locator("div").filter(has_text=re.compile(r"^Ім’я$")).get_by_role("textbox")

        self.dob_day = page.get_by_role("textbox", name="Число")
        self.dob_month = page.get_by_role("textbox", name="Місяць")
        self.dob_year = page.get_by_role("textbox", name="Місяць")

        self.submit_button = page.get_by_role("button", name="Зареєструватись")

    def fill_information(self, lastname, name, surname, dob_day, dob_month, dob_year):
        self.lastname.fill(lastname)
        self.name.fill(name)
        self.surname.fill(surname)
        self.dob_day.fill(dob_day)
        self.dob_month.fill(dob_month)
        self.dob_year.fill(dob_year)
        self.submit_button.click()