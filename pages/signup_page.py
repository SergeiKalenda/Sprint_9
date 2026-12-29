import allure
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage
import locators as loc


class SignupPage(BasePage):
    @allure.step("Заполнить форму регистрации")
    def fill_form(self, user):
        self._type(loc.FIRST_NAME, user["first_name"])
        self._type(loc.LAST_NAME, user["last_name"])
        self._type(loc.USERNAME, user["username"])
        self._type(loc.EMAIL, user["email"])
        self._type(loc.PASSWORD, user["password"])
        return self

    @allure.step("Нажать «Создать аккаунт»")
    def submit(self):
        self._visible(loc.SUBMIT).click()
        self.wait.until(EC.url_contains("/signin"))
        return self
