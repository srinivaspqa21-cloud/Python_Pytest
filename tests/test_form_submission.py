from pages.login_page import LoginPage
from pages.form_page import FormPage
from faker import Faker

fake = Faker()

def test_form_submission(driver, config):
    login = LoginPage(driver)
    login.load(config["base_url"])
    login.login(config["username"], config["password"])
    form = FormPage(driver)
    form.fill_form(fake.first_name(), fake.last_name(), fake.postcode())
    form.finish_order()

    assert "THANK YOU" in form.success_message().upper()



