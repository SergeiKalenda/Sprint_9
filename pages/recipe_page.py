import allure
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage
import locators as loc


class RecipePage(BasePage):
    @allure.step("Заполнить форму рецепта")
    def fill_recipe(self, name, ingredient, amount, cooking_time, description):
        self._type(loc.RECIPE_NAME, name)
        self._click(loc.TAG_BREAKFAST)
        self._type(loc.INGREDIENT_INPUT, ingredient)
        self._click(self._format(loc.INGREDIENT_OPTION, name=ingredient))
        self._type(loc.INGREDIENT_AMOUNT, amount)
        self._click(loc.ADD_INGREDIENT)
        self._type(loc.COOKING_TIME, cooking_time)
        self._type(loc.DESCRIPTION, description)
        self.wait.until(
            EC.presence_of_element_located(loc.FILE_INPUT)
        ).send_keys(str(loc.RECIPE_IMAGE))
        return self

    def _format(self, locator, **params):
        by, value = locator
        return by, value.format(**params)

    @allure.step("Нажать «Создать рецепт»")
    def submit(self):
        self._click(loc.CREATE_RECIPE_BUTTON)
        return self
