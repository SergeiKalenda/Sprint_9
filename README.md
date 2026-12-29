# Sprint_9 — UI-автотесты Foodgram

Учебный проект: Page Object-тесты для Foodgram (`https://foodgram-frontend-1.foodgram.education-services.ru`) на Selenium, pytest и Allure. Тесты запускаются в Chrome через Selenoid в Docker Compose и в GitHub Actions.

## Структура

- `tests/test_signup.py` — создание аккаунта;
- `tests/test_signin.py` — авторизация;
- `tests/test_recipe.py` — создание рецепта с ингредиентом из списка и загрузкой фото;
- `pages/` — Page Object-классы: `BasePage`, `MainPage`, `SignupPage`, `SigninPage`, `RecipePage`, `RecipeDetailPage`;
- `locators.py` — все локаторы и путь к `assets/recipe.png`;
- `api_helpers.py` — создание тестового пользователя через API Foodgram;
- `test_data.py` — тестовые данные рецепта и генератор уникального названия;
- `assets/recipe.png` — изображение для загрузки в форме рецепта;
- `conftest.py` — браузер (локальный Chrome или Selenoid), фикстура пользователя и фикстуры Page Object;
- `Dockerfile` — образ с тестами;
- `docker-compose.yml` — Selenoid и тесты;
- `selenoid/browser.json` — конфигурация браузера Selenoid;
- `.github/workflows/ci.yml` — сборка, прогон, Allure и artifacts.

## Запуск локально без Selenoid

```powershell
py -m pip install -r requirements.txt
py -m pytest -v
```

Без переменной `SELENOID_URI` тесты запускают локальный headless Chrome.

## Запуск в Docker Compose с Selenoid

```powershell
docker pull selenoid/chrome:128.0
docker compose up --build --abort-on-container-exit --exit-code-from tests
```

Тесты в контейнере обращаются к Selenoid по `http://selenoid:4444/wd/hub`.

## Allure

```powershell
allure generate allure-results -o allure-report --clean
allure open allure-report
```

Готовый отчёт лежит в `allure-report/index.html`.

## GitHub Actions

Workflow запускается на push, pull request и вручную. Он собирает образ, поднимает Selenoid, прогоняет тесты, генерирует Allure-отчёт и загружает его как artifact.

## Успешный CI-пайплайн

![Успешный запуск GitHub Actions](ci-success.png)
