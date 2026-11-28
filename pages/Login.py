from playwright.sync_api import Page


class Login:
    def __init__(self,page:Page):
        self.page=page
        self.username=page.get_by_placeholder("Username")
        self.password=page.get_by_placeholder("Password")
        self.loginButton=page.get_by_role("button",name="Login")

    def enter_userName(self,uname):
        self.username.fill(uname)
    def enter_password(self,password):
        self.password.fill(password)
    def click_login(self):
        self.loginButton.click()