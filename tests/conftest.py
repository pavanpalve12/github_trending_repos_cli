from datetime import date

import pytest
# tests/helpers.py (or inline at top of test file)
class FakeRequest:
    def __init__(self, url="https://api.github.com/search/repositories", method="GET", headers=None, body=None):
        self.url = url
        self.method = method
        self.headers = headers or {}
        self.body = body

class FakeResponse:
    def __init__(self, status_code=200, json_data=None, headers=None, request=None):
        self.status_code = status_code
        self._json = json_data or {}
        self.headers = headers or {}
        self.request = request or FakeRequest()

    def json(self):
        return self._json
