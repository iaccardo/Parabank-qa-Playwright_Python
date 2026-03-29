import pytest
from fixtures.user_fixture import register_new_user


@pytest.fixture
def logged_user(page):

    accounts_page = register_new_user(page)

    return accounts_page