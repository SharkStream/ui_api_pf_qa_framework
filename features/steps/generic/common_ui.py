from behave import then


@then('I can see the welcome dashboard with "{username}" user')
def step_impl(context, username):
    expected_welcome_text = f"Hi, {username}!"
    secure_page = context.page_factory.get_secure_page(context)
    secure_page.verify_text_present(expected_welcome_text)

@then('I can see "{link}" link on the page')
def step_impl(context, link):
    secure_page = context.page_factory.get_secure_page(context)
    secure_page.verify_link_present(link)