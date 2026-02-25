from pages.base_page import BasePage

class InnGenerator(BasePage):
    def __init__(self, page):
        super().__init__(page)

        self.web_addr = "https://inn.1money.online/"

        self.dob_field = page.get_by_role("textbox", name="enter date in dd.mm.yyyy")
        self.generate_button = page.get_by_role("button", name="GENERATE!")
        self.inn_field = page.get_by_role("textbox", name="result copy")
        # self.copy_button = page.get_by_role("button", name="copy")

    def get_inn(self, dob: str)-> str:
        return_url = self.page.url
        self.page.goto(self.web_addr)
        self.dob_field.fill(dob)
        self.generate_button.click()

        self.inn_field.wait_for(state="visible")
        inn = self.inn_field.input_value()
        if not inn:
            self.page.wait_for_function(
                "() => {" +
                "    const el = document.querySelector('[aria-label=\"result copy\"], [name=\"result copy\"], input');" +
                "    return el && 'value' in el && String(el.value || '').trim().length > 0;" +
                "}"
            )
            inn = self.inn_field.input_value()

        self.page.goto(return_url)
        return inn