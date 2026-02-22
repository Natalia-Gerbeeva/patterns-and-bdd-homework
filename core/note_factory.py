from behave import when, then
import requests

BASE_URL = "http://127.0.0.1:8000"


@when("I request the list of notes")
def step_get_notes(context):
    context.response = requests.get(f"{BASE_URL}/notes")


@then("the response should contain a list of notes")
def step_check_list(context):
    data = context.response.json()
    assert isinstance(data, list), f"Expected list, got {type(data)}. Body: {data}"