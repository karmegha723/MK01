from conftest import launch
from pages.Login import Login
from config.config import username,password,username1,password2


class Testlogin():

    def test_valid_login(self, launch):

        page = launch
        login = Login(page)
        login.enter_userName(username)
        login.enter_password(password)
        login.click_login()

        print("Login successful")

        assert page.url.endswith("/inventory.html")

    def test_invalid_login(self, launch):
        page = launch
        login = Login(page)
        login.enter_userName(username1)
        login.enter_password(password2)
        login.click_login()
        print("Login unsuccessful")
