from pages.base_page import BasePage

class Step7(BasePage):
    def __init__(self, page):
        super().__init__(page)

        self.slider = page.get_by_role("article").locator("div").filter(has_text="Сума кредитуСума кредиту1000").locator("p-slider span").nth(1).click()