import csv
import pytest
from pathlib import Path
from playwright.sync_api import Page, expect
from Pages.login_page import LoginPage


LOGIN_SCENARIOS = [
    # (username,         password,                expected_flash_text)
    ("tomsmith",         "SuperSecretPassword!",  "secure area"),           # happy path
    ("wronguser",        "SuperSecretPassword!",  "Your username is invalid"),  # bad username
    ("tomsmith",         "wrongpassword",         "Your password is invalid"),  # bad password
    ("",                 "",                      "Your username is invalid"),  # empty creds
]

@pytest.mark.parametrize(
    "username, password, expected",
    LOGIN_SCENARIOS,
    ids=["valid", "bad_user", "bad_pass", "empty"],
)
def test_login_scenarios(page: Page, username: str, password: str, expected: str):
    page.goto("/login")
    page.get_by_label("Username").fill(username)
    page.get_by_label("Password").fill(password)
    page.get_by_role("button", name="Login").click()
    expect(page.locator("#flash")).to_contain_text(expected)

def load_csv_data() -> list[tuple[str, str, str]]:

    csv_path = Path(__file__).parent / "test_data.csv"
    rows = []
    with open(csv_path, newline="") as f:
        for row in csv.DictReader(f):
            rows.append((row["username"], row["password"], row["expected"]))
    return rows


@pytest.mark.parametrize("username, password, expected", load_csv_data())
def test_login_from_csv(page: Page, username: str, password: str, expected: str):

    page.goto("/login")
    page.get_by_label("Username").fill(username)
    page.get_by_label("Password").fill(password)
    page.get_by_role("button", name="Login").click()
    expect(page.locator("#flash")).to_contain_text(expected)


DYNAMIC_CONTROL_SCENARIOS = [
    # (action_label,  expected_message,  input_should_be_enabled)
    ("Enable",  "It's enabled!",   True),
    ("Disable", "It's disabled!",  False),
]

@pytest.mark.parametrize(
    "action, expected_message, should_be_enabled",
    DYNAMIC_CONTROL_SCENARIOS,
    ids=["enable", "disable"],
)
def test_dynamic_controls(
    page: Page, action: str, expected_message: str, should_be_enabled: bool
):

    page.goto("/dynamic_controls")
    if action == "Disable":
        page.get_by_role("button", name="Enable").click()
        expect(page.locator("#message")).to_have_text("It's enabled!", timeout=10_000)
    page.get_by_role("button", name=action).click()
    expect(page.locator("#message")).to_have_text(expected_message, timeout=10_000)
    text_input = page.locator("input[type='text']")
    if should_be_enabled:
        expect(text_input).to_be_enabled()
    else:
        expect(text_input).to_be_disabled()


@pytest.mark.parametrize(
    "username, password, expected",
    LOGIN_SCENARIOS,
    ids=["valid", "bad_user", "bad_pass", "empty"],
)
def test_login_with_pom(page: Page, username: str, password: str, expected: str):

    LoginPage(page).open().login(username, password).expect_message(expected)
