from uuid import uuid4


def make_recipe_name():
    return f"Автотест рецепт {uuid4().hex[:8]}"


def make_user():
    suffix = uuid4().hex[:10]
    return {
        "username": f"ui{suffix}",
        "email": f"ui{suffix}@example.com",
        "password": "V3ry-Un1que!Pass-2026",
        "first_name": "Иван",
        "last_name": "Тестов",
    }


RECIPE_INGREDIENT = "яйца куриные"
RECIPE_AMOUNT = "2"
RECIPE_COOKING_TIME = "15"
RECIPE_DESCRIPTION = "Учебный рецепт для автотеста"
SIGNIN_PATH = "/signin"
RECIPES_PATH = "/recipes"
