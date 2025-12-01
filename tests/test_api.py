import pytest
import sys
from trending_repos_cli import api as api_module
from datetime import date
from tests.conftest import FakeResponse, FakeRequest

# ---------------------------------------------------------
# Fake date class for freezing date.today()
# ---------------------------------------------------------
class FakeDate(date):
    """A date subclass with overrideable today() for testing."""
    _today = None

    @classmethod
    def today(cls):
        if cls._today is None:
            raise ValueError("FakeDate._today is not set. Use freeze_today fixture.")
        return cls._today

# ---------------------------------------------------------
# Pytest fixture for freezing today's date
# ---------------------------------------------------------
import pytest

BASE_URL = "https://api.github.com/search/repositories"
HEADERS = {"Accept": "application/vnd.github.v3+json", "User-Agent": "trending_repos_cli"}
PARAMS = {"q": "is:public", "sort": "stars", "order": "desc", "per_page": 5, "page": 1}

# --- 1) success case: requests.get returns 200 with items ---
def test_fetch_github_repos_success(monkeypatch):
    items = [{"id": 1, "name": "r1"}, {"id": 2, "name": "r2"}]
    fake_resp = FakeResponse(status_code=200, json_data={"items": items}, headers={"X-RateLimit-Remaining": "10"})
    # patch the requests.get used inside your api module
    monkeypatch.setattr(api_module.requests, "get", lambda url, headers, params, timeout: fake_resp)

    result = api_module.fetch_github_repos(BASE_URL, HEADERS, PARAMS, limit=5, verbose=True)

    assert isinstance(result, list)
    assert len(result) == 2
    assert result[0]["name"] == "r1"


# --- 2) rate-limited case: requests.get returns 403; expect SystemExit and printed message ---
def test_fetch_github_repos_rate_limited(monkeypatch, capsys):
    fake_headers = {"X-RateLimit-Remaining": "0", "X-RateLimit-Reset": "9999999999"}
    fake_resp = FakeResponse(status_code=403, json_data={"message": "API rate limit exceeded"}, headers=fake_headers)
    monkeypatch.setattr(api_module.requests, "get", lambda url, headers, params, timeout: fake_resp)

    with pytest.raises(SystemExit):
        api_module.fetch_github_repos(BASE_URL, HEADERS, PARAMS, limit=5, verbose=True)

    captured = capsys.readouterr()
    out = captured.out + captured.err
    assert "rate" in out.lower() or "rate limit" in out.lower() or "403" in out


# --- 3) invalid query: GitHub returns 422 Unprocessable Entity ---
def test_fetch_github_repos_invalid_query(monkeypatch, capsys):
    fake_resp = FakeResponse(status_code=422, json_data={"message": "Invalid search request"}, headers={})
    monkeypatch.setattr(api_module.requests, "get", lambda url, headers, params, timeout: fake_resp)

    with pytest.raises(SystemExit):
        api_module.fetch_github_repos(BASE_URL, HEADERS, PARAMS, limit=5, verbose=False)

    captured = capsys.readouterr()
    out = captured.out + captured.err
    assert "unprocessable" in out.lower() or "invalid" in out.lower() or "422" in out


# --- 4) server error: 503 -> expect SystemExit (or retry behavior if implemented) ---
def test_fetch_github_repos_server_error(monkeypatch, capsys):
    fake_resp = FakeResponse(status_code=503, json_data={"message": "Service Unavailable"}, headers={})
    monkeypatch.setattr(api_module.requests, "get", lambda url, headers, params, timeout: fake_resp)

    with pytest.raises(SystemExit):
        api_module.fetch_github_repos(BASE_URL, HEADERS, PARAMS, limit=5, verbose=True)

    captured = capsys.readouterr()
    out = captured.out + captured.err
    assert "service" in out.lower() or "503" in out
