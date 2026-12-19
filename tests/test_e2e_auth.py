import os, uuid, pytest
from playwright.sync_api import expect, sync_playwright

BASE_URL = os.getenv("APP_BASE_URL", "http://127.0.0.1:8000")

@pytest.fixture(scope="module")
def browser_page():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_context().new_page()
        yield page
        browser.close()

def test_register_positive(browser_page):
    email = f"e2e_{uuid.uuid4().hex[:8]}@example.com"
    browser_page.goto(f"{BASE_URL}/register")
    browser_page.fill("#email", email)
    browser_page.fill("#password", "StrongPass123!")
    browser_page.fill("#confirm-password", "StrongPass123!")
    with browser_page.expect_response(lambda r: r.url.endswith("/register") and r.request.method == "POST") as resp:
        browser_page.click("button[type='submit']")
    assert resp.value.status == 201
    expect(browser_page.locator("#message")).to_contain_text("Registration successful")
    assert browser_page.evaluate("() => localStorage.getItem('access_token')")

def test_register_negative_short_password(browser_page):
    browser_page.goto(f"{BASE_URL}/register")
    browser_page.fill("#email", f"short_{uuid.uuid4().hex[:8]}@example.com")
    browser_page.fill("#password", "123")
    browser_page.fill("#confirm-password", "123")
    browser_page.click("button[type='submit']")
    expect(browser_page.locator("#message")).to_contain_text("at least 8 characters")

def test_login_positive_and_negative(browser_page):
    email = f"login_{uuid.uuid4().hex[:8]}@example.com"
    password = "StrongPass123!"
    browser_page.goto(f"{BASE_URL}/register")
    browser_page.fill("#email", email)
    browser_page.fill("#password", password)
    browser_page.fill("#confirm-password", password)
    browser_page.click("button[type='submit']")
    expect(browser_page.locator("#message")).to_contain_text("Registration successful")

    browser_page.goto(f"{BASE_URL}/login")
    browser_page.fill("#email", email)
    browser_page.fill("#password", "WrongPass999!")
    with browser_page.expect_response(lambda r: r.url.endswith("/login") and r.request.method == "POST") as bad_resp:
        browser_page.click("button[type='submit']")
    assert bad_resp.value.status == 401
    expect(browser_page.locator("#message")).to_contain_text("Invalid credentials")

    browser_page.fill("#password", password)
    with browser_page.expect_response(lambda r: r.url.endswith("/login") and r.request.method == "POST") as ok_resp:
        browser_page.click("button[type='submit']")
    assert ok_resp.value.status == 200
    expect(browser_page.locator("#message")).to_contain_text("Login successful")
    assert browser_page.evaluate("() => localStorage.getItem('access_token')")
