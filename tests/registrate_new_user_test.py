import pytest
import os
from dotenv import load_dotenv

load_dotenv()

def test_registrate_new_user_test(login_page, registration1_5, registration1_6, registration2, registration3, registration4, registration7, add_easypay_card):
    login_page.navigate(os.getenv("BASE_URL"))
    login_page.fill_phone(os.getenv("NEW_USER_PHONE"))
    registration1_5.fill_information(
        lastname=os.getenv("NEW_USER_LASTNAME"),
        name=os.getenv("NEW_USER_FIRSTNAME"),
        surname=os.getenv("NEW_USER_SURNAME"),
        dob_day=os.getenv("NEW_USER_DOB_DAY"),
        dob_month=os.getenv("NEW_USER_DOB_MONTH"),
        dob_year=os.getenv("NEW_USER_DOB_YEAR")
    )

    registration1_6.fill_information(
        otp=os.getenv("OTP")
    )

    registration2.fill_information(
        passport_series=os.getenv("NEW_USER_PASSPORT_SERIES"),
        passport_number=os.getenv("NEW_USER_PASSPORT_NUMBER"),
        passport_issued_by=os.getenv("NEW_USER_PASSPORT_ISSUED_BY"),
        date_of_issue=os.getenv("NEW_USER_PASSPORT_ISSUE_DAY"),
        month_of_issue=os.getenv("NEW_USER_PASSPORT_ISSUE_MONTH"),
        year_of_issue=os.getenv("NEW_USER_PASSPORT_ISSUE_YEAR"),
        dob_date="{}.{}.{}".format(
            os.getenv("NEW_USER_DOB_DAY"),
            os.getenv("NEW_USER_DOB_MONTH"), 
            os.getenv("NEW_USER_DOB_YEAR")
        )
    )

    registration3.fill_information(
        city=os.getenv("NEW_USER_CITY"),
        street=os.getenv("NEW_USER_STREET"),
        house=os.getenv("NEW_USER_HOUSE"),
        flat=os.getenv("NEW_USER_FLAT")
    )

    registration4.fill_information(
        monthly_income=os.getenv("NEW_USER_MONTHLY_INCOME"),
        monthly_expenses=os.getenv("NEW_USER_MONTHLY_EXPENSES"),
        email=os.getenv("NEW_USER_EMAIL")
    )

    registration7.apply_loan_request()
    
    registration7.add_card(
        card_number=os.getenv("EASYPAY_CARD_NUMBER"),
        expiry_date=os.getenv("EASYPAY_CARD_EXPIRATION"),
        cvv=os.getenv("EASYPAY_CARD_CVV")
    )