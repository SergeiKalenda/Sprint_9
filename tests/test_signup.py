import allure

from test_data import SIGNIN_PATH, make_user


@allure.epic("Foodgram UI")
@allure.feature("Создание аккаунта")
class TestSignup:
    @allure.title("Регистрация нового пользователя и переход на форму входа")
    def test_signup_redirects_to_signin(
        self, signin_page, signup_page
    ):
        user = make_user()
        signin_page.open_signin()
        signin_page.open_signup()
        signup_page.fill_form(user).submit()

        assert SIGNIN_PATH in signup_page.current_url()
        assert signin_page.is_login_title_visible() is True
