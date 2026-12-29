import allure

from test_data import (
    RECIPE_AMOUNT,
    RECIPE_COOKING_TIME,
    RECIPE_DESCRIPTION,
    RECIPE_INGREDIENT,
    make_recipe_name,
)


@allure.epic("Foodgram UI")
@allure.feature("Создание рецепта")
class TestRecipe:
    @allure.title("Создание рецепта с ингредиентом из списка и загрузкой фото")
    def test_create_recipe(
        self,
        main_page,
        signin_page,
        recipe_page,
        recipe_detail_page,
        api_user,
    ):
        name = make_recipe_name()
        main_page.open_main()
        main_page.open_signin()
        signin_page.login(
            api_user["username"], api_user["password"]
        )
        main_page.open_create_recipe()
        recipe_page.fill_recipe(
            name,
            RECIPE_INGREDIENT,
            RECIPE_AMOUNT,
            RECIPE_COOKING_TIME,
            RECIPE_DESCRIPTION,
        )
        recipe_page.submit()

        assert recipe_detail_page.wait_recipe_name(name) is True
        assert main_page.open_main().wait_recipe_card(name) is True
