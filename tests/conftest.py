import pytest
from pages.login_page import LoginPage
from pages.personal_account_page import PersonalAccountPage
import os
from dotenv import load_dotenv

load_dotenv()

@pytest.fixture
def login_page(page):
    """
    Фикстура для инициализации страницы логина.
    Аргумент 'page' — это встроенная фикстура из pytest-playwright,
    которая автоматически запускает браузер и открывает новую вкладку.
    """
    return LoginPage(page)

@pytest.fixture
def personal_account_page(page):
    return PersonalAccountPage(page)

@pytest.fixture
def authenticated_page(page, login_page):
    url = os.getenv("BASE_URL")
    phone = os.getenv("PHONE")
    otp = os.getenv("OTP")

    login_page.navigate(url)
    login_page.login(phone, otp)

    page.wait_for_url(os.getenv("PERSONAL_ACCOUNT_URL"))

    return page
