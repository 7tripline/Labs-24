from behave import given, when, then
from main import slugify, unique_slug

@given('the title "{title}"')
def title_step(context, title):
    context.title = title

@given('existing slugs "{values}"')
def existing_step(context, values):
    context.existing = set(values.split(','))

@when('a slug is generated')
def generate_step(context):
    context.result = slugify(context.title)

@when('a unique slug is generated')
def unique_step(context):
    context.result = unique_slug(context.title, context.existing)

@then('the slug is "{expected}"')
def expected_step(context, expected):
    assert context.result == expected

@then('the slug is empty')
def empty_step(context):
    assert context.result == ''
