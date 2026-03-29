from playwright.sync_api import Page, expect
from pages.accounts_overview_page import AccountsOverviewPage
from pages.register_page import RegisterPage


class LoginPage:

    def __init__(self, page: Page):

        self.page = page

        self.username_input = page.locator('input[name="username"]')
        self.password_input = page.locator('input[name="password"]')
        self.login_button = page.locator('input[value="Log In"]')

        self.register_link = page.get_by_role("link", name="Register")

    # ------------------------------------------------
    # loading page
    # ------------------------------------------------
    def wait_until_loaded(self):

        expect(self.username_input).to_be_visible(timeout=10000)

    # ------------------------------------------------
    # login
    # ------------------------------------------------
    def login(self, username: str, password: str):

        self.username_input.fill(username)
        self.password_input.fill(password)

        self.login_button.click()

        accounts_page = AccountsOverviewPage(self.page)

        return accounts_page

    # ------------------------------------------------
    # Register Page
    # ------------------------------------------------
    def click_register(self):

        self.register_link.click()

        register_page = RegisterPage(self.page)

        return register_page