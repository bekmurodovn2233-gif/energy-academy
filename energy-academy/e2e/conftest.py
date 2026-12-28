"""Pytest configuration and opaque-box fixtures for ENERGY ENGINEERING ACADEMY E2E tests.

STRICT OPAQUE-BOX CONTRACT:
- Zero imports from backend/, app/, or frontend/.
- Interacts exclusively via HTTP (httpx) and headless Chromium (playwright).
"""

from __future__ import annotations

import os
import uuid
from collections.abc import Callable, Generator
from typing import Any

import httpx
import pytest

from helpers import assert_json_response

DEFAULT_API_BASE_URL = "http://localhost:8000/api/v1"
DEFAULT_WEB_BASE_URL = "http://localhost:5173"
DEFAULT_HTTP_TIMEOUT = 45.0


@pytest.fixture(scope="session")
def api_base_url() -> str:
    return os.environ.get("EEA_API_BASE_URL", DEFAULT_API_BASE_URL).rstrip("/")


@pytest.fixture(scope="session")
def web_base_url() -> str:
    return os.environ.get("EEA_WEB_BASE_URL", DEFAULT_WEB_BASE_URL).rstrip("/")


@pytest.fixture(scope="session")
def http_timeout() -> float:
    raw = os.environ.get("EEA_HTTP_TIMEOUT", str(DEFAULT_HTTP_TIMEOUT))
    return float(raw)


@pytest.fixture()
def http_client(api_base_url: str, http_timeout: float) -> Generator[httpx.Client, None, None]:
    with httpx.Client(
        base_url=api_base_url,
        timeout=httpx.Timeout(http_timeout),
        follow_redirects=True,
    ) as client:
        yield client


@pytest.fixture()
def research_http_client(api_base_url: str, http_timeout: float) -> Generator[httpx.Client, None, None]:
    research_timeout = max(http_timeout, 120.0)
    with httpx.Client(
        base_url=api_base_url,
        timeout=httpx.Timeout(research_timeout),
        follow_redirects=True,
    ) as client:
        yield client


@pytest.fixture()
def register_and_login(http_client: httpx.Client) -> Callable[..., dict[str, Any]]:
    """Factory fixture that registers a unique username+password user, logs in, and returns auth context."""

    def _factory(
        role: str = "student",
        preferred_lang: str = "uz",
        full_name: str | None = None,
        password: str = "EnergyTest#2026!",
    ) -> dict[str, Any]:
        uid = uuid.uuid4().hex[:12]
        username = f"e2e_{uid}"
        display_name = full_name or f"E2E {role.title()} {uid[:6]}"

        reg_payload = {
            "username": username,
            "password": password,
            "full_name": display_name,
            "role": role,
            "preferred_lang": preferred_lang,
        }
        reg_resp = http_client.post("/auth/register", json=reg_payload)
        reg_data = assert_json_response(reg_resp, expected_statuses=(200, 201))

        login_resp = http_client.post(
            "/auth/login",
            json={"username": username, "password": password},
        )
        login_data = assert_json_response(login_resp, expected_statuses=(200,))

        access_token = login_data.get("access_token")
        refresh_token = login_data.get("refresh_token")
        assert isinstance(access_token, str) and len(access_token) > 10, (
            f"Missing valid access_token in login response: {login_data}"
        )
        assert isinstance(refresh_token, str) and len(refresh_token) > 10, (
            f"Missing valid refresh_token in login response: {refresh_token}"
        )

        headers = {"Authorization": f"Bearer {access_token}"}
        user = login_data.get("user") or reg_data.get("user")
        if not isinstance(user, dict) or not user.get("username"):
            me_resp = http_client.get("/auth/me", headers=headers)
            user = assert_json_response(me_resp, expected_statuses=(200,))

        return {
            "username": username,
            "password": password,
            "user": user,
            "access_token": access_token,
            "refresh_token": refresh_token,
            "headers": headers,
        }

    return _factory


@pytest.fixture()
def student_auth(register_and_login: Callable[..., dict[str, Any]]) -> dict[str, Any]:
    return register_and_login(role="student", preferred_lang="uz")


@pytest.fixture()
def engineer_auth(register_and_login: Callable[..., dict[str, Any]]) -> dict[str, Any]:
    return register_and_login(role="engineer", preferred_lang="en")


@pytest.fixture()
def admin_auth(http_client: httpx.Client) -> dict[str, Any] | None:
    """Authenticate as Founder admin if EEA_ADMIN_USERNAME/FOUNDER_USERNAME & password are set."""
    admin_username = os.environ.get("EEA_ADMIN_USERNAME") or os.environ.get("FOUNDER_USERNAME")
    admin_password = os.environ.get("EEA_ADMIN_PASSWORD") or os.environ.get("FOUNDER_PASSWORD")
    if not admin_username or not admin_password:
        return None
    resp = http_client.post(
        "/auth/login",
        json={"username": admin_username, "password": admin_password},
    )
    data = assert_json_response(resp, expected_statuses=(200,))
    access_token = data["access_token"]
    refresh_token = data.get("refresh_token")
    headers = {"Authorization": f"Bearer {access_token}"}
    me_resp = http_client.get("/auth/me", headers=headers)
    user = assert_json_response(me_resp, expected_statuses=(200,))
    return {
        "username": admin_username,
        "password": admin_password,
        "user": user,
        "access_token": access_token,
        "refresh_token": refresh_token,
        "headers": headers,
    }


@pytest.fixture()
def browser_page() -> Generator[tuple[Any, list[str]], None, None]:
    """Provide a headless Chromium Playwright page with an attached pageerror listener."""
    from playwright.sync_api import sync_playwright

    page_errors: list[str] = []
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(viewport={"width": 1440, "height": 900})
        page = context.new_page()
        page.on("pageerror", lambda exc: page_errors.append(str(exc)))
        try:
            yield page, page_errors
        finally:
            context.close()
            browser.close()
