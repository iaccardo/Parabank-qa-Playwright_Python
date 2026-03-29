from fixtures.user_fixture import register_new_user


def test_register_user(page):

    accounts_page = register_new_user(page)

    accounts_page.wait_until_loaded()