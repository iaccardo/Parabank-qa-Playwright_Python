from playwright.sync_api import Page, expect
from pages.open_new_account_page import OpenNewAccountPage


class AccountsOverviewPage:

    def __init__(self, page: Page):

        self.page = page

        self.success_message = page.get_by_text("Your account was created successfully")

        # page title
        self.accounts_overview_title = page.get_by_role("heading", name="Accounts Overview")

        self.open_new_account_link = page.get_by_role("link", name="Open New Account")
        self.logout_link = page.get_by_role("link", name="Log Out")

    def wait_until_loaded(self):

        if self.success_message.is_visible():
            expect(self.success_message).to_be_visible(timeout=15000)
            return

        expect(self.accounts_overview_title).to_be_visible(timeout=15000)

    def go_to_open_new_account(self):

        self.open_new_account_link.click()

        open_page = OpenNewAccountPage(self.page)
        open_page.wait_until_loaded()

        return open_page

    def logout(self):

        self.logout_link.click()

    def verify_account_present(self, account_number):

        account_locator = self.page.get_by_role("link", name=account_number)

        expect(account_locator).to_be_visible(timeout=10000)