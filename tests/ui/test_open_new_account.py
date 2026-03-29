from playwright.sync_api import expect


def test_open_new_account(logged_user):

    open_page = logged_user.go_to_open_new_account()

    account_opened_page = open_page.open_new_account()

    account_opened_page.wait_until_loaded()

    new_account_number = account_opened_page.get_new_account_number()

    
    assert new_account_number != ""

    accounts_page = account_opened_page.go_to_accounts_overview()

    accounts_page.verify_account_present(new_account_number)