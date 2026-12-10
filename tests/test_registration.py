from faker import Faker
from models.user import User
from pages.registration_page import RegistrationPage

fake = Faker()

def test_registration_success(driver):
    registration_page = RegistrationPage(driver)

    user = User(
        first_name=fake.first_name(),
        last_name=fake.last_name(),
        email=fake.email(),
        password=fake.password(),
    )

    registration_page.open_registration_form()
    registration_page.fill_first_name(user.first_name)
    registration_page.fill_last_name(user.last_name)
    registration_page.fill_email(user.email)
    registration_page.fill_password(user.password)
    registration_page.fill_confirm_password(user.password)
    registration_page.submit_registration()

    assert registration_page.is_register() is True