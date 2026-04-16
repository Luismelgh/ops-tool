"""
ApiAgent – fetches data from a REST endpoint and returns parsed JSON.

By default it uses the free JSONPlaceholder mock API so no credentials are needed.
Point API_BASE_URL at any real API to use a live data source instead.
"""

import json
import urllib.error
import urllib.request
from typing import Any

from config import settings
from .base import BaseAgent


class ApiAgent(BaseAgent):
    """Generic HTTP GET agent with JSON response parsing."""

    def __init__(self, endpoint: str, name: str | None = None) -> None:
        super().__init__(name=name or f"ApiAgent[{endpoint}]")
        self.endpoint = endpoint.lstrip("/")

    # ------------------------------------------------------------------
    # BaseAgent implementation
    # ------------------------------------------------------------------

    def _execute(self, **params: Any) -> Any:
        url = f"{settings.api_base_url}/{self.endpoint}"
        if params:
            query = "&".join(f"{k}={v}" for k, v in params.items())
            url = f"{url}?{query}"

        self.logger.debug("GET %s", url)

        req = urllib.request.Request(url, headers={"Accept": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=settings.request_timeout) as resp:
                raw = resp.read()
                data = json.loads(raw)
                self.logger.debug("Response (%d bytes): %s", len(raw), data)
                return data
        except urllib.error.HTTPError as exc:
            raise RuntimeError(f"HTTP {exc.code} from {url}") from exc
        except urllib.error.URLError as exc:
            raise RuntimeError(f"Network error reaching {url}: {exc.reason}") from exc
