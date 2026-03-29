from playwright.sync_api import Page, expect
from pages.account_opened_page import AccountOpenedPage


class OpenNewAccountPage:

    def __init__(self, page: Page):

        self.page = page

        self.title = page.get_by_role("heading", name="Open New Account")

        self.account_type_select = page.locator("#type")
        self.from_account_select = page.locator("#fromAccountId")

        self.open_account_button = page.get_by_role("button", name="Open New Account")

    # ------------------------------------------------
    # loading page
    # ------------------------------------------------
    def wait_until_loaded(self):

        expect(self.title).to_be_visible(timeout=10000)

    # ------------------------------------------------
    # Open new account
    # ------------------------------------------------
    def open_new_account(self):

        self.account_type_select.select_option("0")

        self.open_account_button.click()

        account_opened_page = AccountOpenedPage(self.page)

        return account_opened_page