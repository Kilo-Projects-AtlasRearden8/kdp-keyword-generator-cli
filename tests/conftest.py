"""Shared test fixtures: a fake urllib response acting as a mock endpoint."""

import json
from unittest.mock import MagicMock


class MockResponse:
    """Stand-in for urllib.response.addinfourl returned by urlopen."""

    def __init__(self, payload, status=200):
        self.status = status
        self._body = json.dumps(payload).encode("utf-8") if not isinstance(payload, bytes) else payload

    def read(self):
        return self._body

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        return False


def mock_urlopen(payload, status=200):
    """Patch target returning this; call args record the outgoing request."""
    mock = MagicMock(return_value=MockResponse(payload, status=status))
    return mock
