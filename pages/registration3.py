from pages.base_page import BasePage

class Registration3(BasePage):
    def __init__(self, page):
        super().__init__(page)

        self.city_field = pagelocator("div").filter(has_text=re.compile(r"^Місто або населенний пункт$")).locator("#list")
        self.city_dnipro_dropdown_item = page.get_by_text("Дніпро", exact=True)
        self.street_field = page.locator("div").filter(has_text=re.compile(r"^Вулиця$")).locator("#list")
        self.house_field = page.locator("div").filter(has_text=re.compile(r"^Дім$")).get_by_role("textbox")
        self.flat_field = page.locator("div").filter(has_text=re.compile(r"^Квартира$")).get_by_role("textbox")
        self.submit_button = page.get_by_role("button", name="Продовжити")


    def fill_information(self, city, street, house, flat):
        self.city_field.fill(city)
        self.city_dnipro_dropdown_item.click()
        self.street_field.fill(street)
        self.house_field.fill(house)
        self.flat_field.fill(flat)
        self.submit_button.click()
