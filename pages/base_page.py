class BasePage:
    def __init__(self, page):
        """
        Инициализация базовой страницы.
        :param page: Объект Page из Playwright
        """
        self.page = page

    def navigate(self, path: str):
        """ Открывает страницу по указанному пути """
        self.page.goto(path)

    def get_title(self):
        """ Возвращает заголовок текущей страницы """
        return self.page.title()

    def wait_for_url(self, url_pattern: str):
        """ Ждет пока URL не станет соответствующим паттерну """
        self.page.wait_for_url(url_pattern)
