import pytest
import os
from dotenv import load_dotenv

load_dotenv()

def test_successful_login(login_page, personal_account_page):
    """ Тест успешного входа в систему """

    PHONE = os.getenv("PHONE")
    OTP = os.getenv("OTP")
    PERSONAL_ACCOUNT_URL = os.getenv("PERSONAL_ACCOUNT_URL")

    login_page.navigate(os.getenv("BASE_URL"))

    login_page.login(PHONE, OTP)

    login_page.wait_for_url(PERSONAL_ACCOUNT_URL)

    assert "Особистий кабінет" in personal_account_page.get_personal_account_title()