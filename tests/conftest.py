import pytest
from pages.login_page import LoginPage
from pages.personal_account_page import PersonalAccountPage
from pages.registration1_5 import Registration1_5
from pages.registration1_6 import Registration1_6
from pages.registration2 import Registration2
from pages.registration3 import Registration3
from pages.registration4 import Registration4
from pages.registration7 import Registration7
from pages.add_easypay_card import AddEasypayCard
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

@pytest.fixture
def registration1_5(page):
    return Registration1_5(page)

@pytest.fixture
def registration1_6(page):
    return Registration1_6(page)

@pytest.fixture
def registration2(page):
    return Registration2(page)

@pytest.fixture
def registration3(page):
    return Registration3(page)

@pytest.fixture
def registration4(page):
    return Registration4(page)

@pytest.fixture
def registration7(page):
    return Registration7(page)

@pytest.fixture
def add_easypay_card(page):
    return AddEasypayCard(page)
