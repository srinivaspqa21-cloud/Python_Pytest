from pages.login_page import LoginPage

def test_login(driver, config):
    login = LoginPage(driver)
    login.load(config["base_url"])
    login.login(config["username"], config["password"])

    assert login.is_logged_in(), "Login failed"
