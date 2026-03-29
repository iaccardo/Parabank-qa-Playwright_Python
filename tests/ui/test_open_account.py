def test_open_account(logged_user):

    accounts_page = logged_user

    open_page = accounts_page.go_to_open_new_account()

    account_opened_page = open_page.open_new_account()

    account_number = account_opened_page.get_new_account_number()

    accounts_page = account_opened_page.go_to_accounts_overview()

    accounts_page.verify_account_present(account_number)