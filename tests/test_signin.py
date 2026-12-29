import allure

from test_data import RECIPES_PATH


@allure.epic("Foodgram UI")
@allure.feature("Авторизация")
class TestSignin:
    @allure.title("Успешная авторизация и отображение кнопки «Выход»")
    def test_signin_existing_user(
        self, main_page, signin_page, api_user
    ):
        main_page.open_main()
        main_page.open_signin()
        signin_page.login(
            api_user["username"], api_user["password"]
        )

        assert RECIPES_PATH in signin_page.current_url()
        assert main_page.is_logout_visible() is True
