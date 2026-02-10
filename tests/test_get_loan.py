import pytest

def test_get_and_close_loan(authenticated_page, personal_account_page):
    """Тест полного цикла: взятие и погашение кредита"""
    
    personal_account_page.apply_loan_request()
    personal_account_page.sign_passport()
    personal_account_page.sign_loan_agreement()
    personal_account_page.close_loan()