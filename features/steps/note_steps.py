from behave import given, when, then
import requests

BASE_URL = "http://127.0.0.1:8000"


# ---------- GIVEN ----------
@given('the note payload with title "{title}" and content "{content}"')
def step_set_payload(context, title, content):
    context.payload = {"title": title, "content": content}
    context.expected_title = title  # важно: ожидаемое название


@given("a non-existing note id")
def step_non_existing_id(context):
    context.note_id = 999999


# ---------- WHEN ----------
@when("I send a request to create the note")
def step_create_note(context):
    context.response = requests.post(f"{BASE_URL}/notes", json=context.payload)

    # сохраняем id созданной заметки, чтобы дальше работать по нему
    # (если API возвращает id)
    try:
        data = context.response.json()
        if "id" in data:
            context.note_id = data["id"]
    except Exception:
        pass


@when("I request the list of notes")
def step_get_notes(context):
    context.response = requests.get(f"{BASE_URL}/notes")


@when("I request the note by id")
def step_get_note_by_id(context):
    context.response = requests.get(f"{BASE_URL}/notes/{context.note_id}")


@when("I delete the note by id")
def step_delete_note_by_id(context):
    context.response = requests.delete(f"{BASE_URL}/notes/{context.note_id}")


@when('I update the note with title "Updated" and content "Updated content"')
def step_update_note(context):
    payload = {"title": "Updated", "content": "Updated content"}
    context.expected_title = "Updated"  # важно: обновили ожидание
    context.response = requests.put(f"{BASE_URL}/notes/{context.note_id}", json=payload)


# ---------- THEN ----------
@then("the response status code should be {status_code}")
def step_check_status(context, status_code):
    assert context.response.status_code == int(status_code), context.response.text


@then("the response should contain the correct title")
def step_check_title(context):
    data = context.response.json()

    # чтобы если вдруг API вернёт не то — сразу было видно тело ответа
    assert "title" in data, f"No 'title' in response. Body: {data}"

    assert data["title"] == context.expected_title, (
        f"Expected title={context.expected_title}, got {data['title']}. Body: {data}"
    )


@then("the response should contain a list of notes")
def step_check_list(context):
    data = context.response.json()
    assert isinstance(data, list), f"Expected list, got {type(data)}. Body: {data}"