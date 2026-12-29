import allure
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage
import locators as loc


class RecipeDetailPage(BasePage):
    @allure.step("Проверить название созданного рецепта")
    def wait_recipe_name(self, name):
        by, value = loc.RECIPE_DETAIL_NAME
        return self.wait.until(
            EC.visibility_of_element_located((by, value.format(name=name)))
        ).is_displayed()
