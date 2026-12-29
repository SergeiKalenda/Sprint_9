import allure
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage
import locators as loc


class SigninPage(BasePage):
    @allure.step("Открыть форму входа")
    def open_signin(self):
        return self.open("/signin")

    @allure.step("Нажать «Создать аккаунт»")
    def open_signup(self):
        self._click(loc.SIGNUP_LINK)
        self.wait.until(EC.url_contains("/signup"))
        return self

    @allure.step("Войти пользователем {username}")
    def login(self, username, password):
        self._type(loc.EMAIL, username)
        self._type(loc.PASSWORD, password)
        self._click(loc.LOGIN_SUBMIT)
        self.wait.until(EC.url_contains("/recipes"))
        return self

    def is_login_title_visible(self):
        return self._visible(loc.SIGNIN_TITLE).is_displayed()
