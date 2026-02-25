from pages.base_page import BasePage
import re

class Registration3(BasePage):
    def __init__(self, page):
        super().__init__(page)

        self.city_field = page.locator("#list").first
        self.city_kyiv_dropdown_item = page.locator("div").filter(has_text=re.compile(r"^Київ Київ, Київ$"))
        self.street_field = page.locator("div").filter(has_text=re.compile(r"^Вулиця$")).get_by_role("textbox")
        self.house_field = page.locator("div").filter(has_text=re.compile(r"^Дім$")).get_by_role("textbox")
        self.flat_field = page.locator("div").filter(has_text=re.compile(r"^Квартира \(якщо є\)$")).get_by_role("textbox")
        self.submit_button = page.get_by_role("button", name="Продовжити")


    def fill_information(self, city, street, house, flat):
        self.city_field.press_sequentially(city, delay=100)
        self.page.wait_for_timeout(1000)
        self.city_kyiv_dropdown_item.click()
        self.street_field.fill(street)
        self.house_field.fill(house)
        self.flat_field.fill(flat)
        self.submit_button.click()
