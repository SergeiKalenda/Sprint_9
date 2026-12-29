from pathlib import Path
from selenium.webdriver.common.by import By

BASE_URL = "https://foodgram-frontend-1.foodgram.education-services.ru"
APP_DIR = Path(__file__).parent
RECIPE_IMAGE = APP_DIR / "assets" / "recipe.png"

SIGNUP_LINK = (By.XPATH, "//a[normalize-space()='Создать аккаунт']")
LOGIN_LINK = (By.XPATH, "//a[normalize-space()='Войти']")
FIRST_NAME = (By.NAME, "first_name")
LAST_NAME = (By.NAME, "last_name")
USERNAME = (By.NAME, "username")
EMAIL = (By.NAME, "email")
PASSWORD = (By.NAME, "password")
SUBMIT = (By.XPATH, "//button[normalize-space()='Создать аккаунт']")
LOGIN_SUBMIT = (By.XPATH, "//button[normalize-space()='Войти']")
SIGNIN_TITLE = (By.XPATH, "//h1[normalize-space()='Войти на сайт']")
CREATE_RECIPE_LINK = (By.XPATH, "//a[normalize-space()='Создать рецепт']")
LOGOUT_BUTTON = (
    By.XPATH,
    "//*[self::a or self::button][normalize-space()='Выход']",
)
RECIPE_NAME = (By.XPATH, "(//input)[1]")
INGREDIENT_INPUT = (By.XPATH, "(//input)[2]")
INGREDIENT_AMOUNT = (By.XPATH, "(//input)[3]")
COOKING_TIME = (By.XPATH, "(//input)[4]")
INGREDIENT_OPTION = (By.XPATH, "//*[normalize-space()='{name}']")
ADD_INGREDIENT = (By.XPATH, "//*[normalize-space()='Добавить ингредиент']")
TAG_BREAKFAST = (By.XPATH, "//*[normalize-space()='Завтрак']")
DESCRIPTION = (By.TAG_NAME, "textarea")
FILE_INPUT = (By.XPATH, "//input[@type='file']")
CREATE_RECIPE_BUTTON = (By.XPATH, "//button[normalize-space()='Создать рецепт']")
RECIPE_CARD_NAME = (By.XPATH, "//*[self::h1 or self::h2 or self::h3 or self::a][normalize-space()='{name}']")
RECIPE_DETAIL_NAME = (By.XPATH, "//*[self::h1 or self::h2 or self::h3][normalize-space()='{name}']")
