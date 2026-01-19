from behave import given
from utils.encryption import decrypt


@given('I am on the login page by logging in through "{username}" user')
def step_impl(context, username):
    username = getattr(context.USERS, f"{username}")
    password = decrypt(getattr(context.USERS, f"{username}_password"))
    login_page = context.page_factory.get_login_page(context)
    login_page.navigate_to(context.ENDPOINTS.login)
    login_page.fill_name_input(username)
    login_page.fill_password_input(password)
    login_page.click_login_button()

