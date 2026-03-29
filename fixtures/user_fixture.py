from utils.random_data import generate_user
from pages.login_page import LoginPage
from config.settings import BASE_URL


def register_new_user(page):

    page.goto(BASE_URL)

    user = generate_user()

    login_page = LoginPage(page)

    register_page = login_page.click_register()

    accounts_page = register_page.register_user(
        user["first_name"],
        user["last_name"],
        user["username"],
        user["password"]
    )

    return accounts_page