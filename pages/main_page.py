import allure
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage
import locators as loc


class MainPage(BasePage):
    @allure.step("Открыть главную страницу рецептов")
    def open_main(self):
        return self.open("/recipes")

    @allure.step("Нажать «Войти»")
    def open_signin(self):
        self._click(loc.LOGIN_LINK)
        self.wait.until(EC.url_contains("/signin"))
        return self

    @allure.step("Открыть вкладку «Создать рецепт»")
    def open_create_recipe(self):
        self._click(loc.CREATE_RECIPE_LINK)
        self.wait.until(EC.url_contains("/recipes/create"))
        return self

    def is_logout_visible(self):
        return self._visible(loc.LOGOUT_BUTTON).is_displayed()

    def wait_recipe_card(self, name):
        by, value = loc.RECIPE_CARD_NAME
        locator = (by, value.format(name=name))
        return self.wait.until(
            EC.visibility_of_element_located(locator)
        ).is_displayed()
