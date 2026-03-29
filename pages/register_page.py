from playwright.sync_api import Page
from config.test_data import ADDRESS, CITY, STATE, ZIP_CODE, PHONE, SSN
from pages.accounts_overview_page import AccountsOverviewPage


class RegisterPage:

    def __init__(self, page: Page):

        self.page = page

        self.first_name = page.locator("#customer\\.firstName")
        self.last_name = page.locator("#customer\\.lastName")
        self.address = page.locator("#customer\\.address\\.street")
        self.city = page.locator("#customer\\.address\\.city")
        self.state = page.locator("#customer\\.address\\.state")
        self.zip = page.locator("#customer\\.address\\.zipCode")
        self.phone = page.locator("#customer\\.phoneNumber")
        self.ssn = page.locator("#customer\\.ssn")

        self.username = page.locator("#customer\\.username")
        self.password = page.locator("#customer\\.password")
        self.confirm_password = page.locator("#repeatedPassword")

        self.register_button = page.locator('input[value="Register"]')

    def register_user(self, first_name, last_name, username, password):

        self.first_name.fill(first_name)
        self.last_name.fill(last_name)

        self.address.fill(ADDRESS)
        self.city.fill(CITY)
        self.state.fill(STATE)
        self.zip.fill(ZIP_CODE)

        self.phone.fill(PHONE)
        self.ssn.fill(SSN)

        self.username.fill(username)
        self.password.fill(password)
        self.confirm_password.fill(password)

        self.register_button.click()

        accounts_page = AccountsOverviewPage(self.page)
        accounts_page.wait_until_loaded()

        return accounts_page