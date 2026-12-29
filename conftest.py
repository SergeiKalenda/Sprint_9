import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from api_helpers import register_user
from pages.main_page import MainPage
from pages.recipe_detail_page import RecipeDetailPage
from pages.recipe_page import RecipePage
from pages.signin_page import SigninPage
from pages.signup_page import SignupPage
from test_data import make_user


@pytest.fixture
def driver():
    options = Options()
    options.add_argument("--window-size=1440,1100")
    options.add_argument("--disable-gpu")
    selenoid = os.getenv("SELENOID_URI")
    if selenoid:
        options.set_capability("browserName", "chrome")
        browser = webdriver.Remote(command_executor=selenoid, options=options)
    else:
        options.add_argument("--headless=new")
        browser = webdriver.Chrome(options=options)
    try:
        browser.set_page_load_timeout(30)
        yield browser
    finally:
        browser.quit()


@pytest.fixture
def api_user():
    user = make_user()
    register_user(user)
    return user


@pytest.fixture
def main_page(driver):
    return MainPage(driver)


@pytest.fixture
def signin_page(driver):
    return SigninPage(driver)


@pytest.fixture
def signup_page(driver):
    return SignupPage(driver)


@pytest.fixture
def recipe_page(driver):
    return RecipePage(driver)


@pytest.fixture
def recipe_detail_page(driver):
    return RecipeDetailPage(driver)
