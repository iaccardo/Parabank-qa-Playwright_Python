from playwright.sync_api import Page, expect


class AccountOpenedPage:

    def __init__(self, page: Page):

        self.page = page

        # title page
        self.title = page.get_by_text("Account Opened!")

        # new account
        self.new_account_link = page.locator("#newAccountId")

        # link menu
        self.accounts_overview_link = page.get_by_role("link", name="Accounts Overview")

    # ------------------------------------------------
    # loading page
    # ------------------------------------------------
    def wait_until_loaded(self):

        expect(self.title).to_be_visible(timeout=10000)

    # ------------------------------------------------
    # get account number 
    # ------------------------------------------------
    def get_new_account_number(self):

        account_number = self.new_account_link.inner_text().strip()

        return account_number

    # ------------------------------------------------
    # Accounts Overview
    # ------------------------------------------------
    def go_to_accounts_overview(self):

        self.accounts_overview_link.click()

        from pages.accounts_overview_page import AccountsOverviewPage

        accounts_page = AccountsOverviewPage(self.page)

        accounts_page.wait_until_loaded()

        return accounts_page