#!/usr/bin/env python3
"""Reusable HTTP agent for automation scripts."""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from typing import Any
from urllib import error, request


@dataclass
class APIRequestConfig:
    """Configuration used by HTTPAgent to call external APIs."""

    url: str
    method: str = "GET"
    timeout_seconds: int = 10
    headers: dict[str, str] = field(default_factory=dict)


class HTTPAgent:
    """Simple agent that executes an HTTP request and parses JSON response."""

    def call(self, config: APIRequestConfig) -> dict[str, Any]:
        req = request.Request(
            url=config.url,
            method=config.method.upper(),
            headers=config.headers,
        )

        try:
            with request.urlopen(req, timeout=config.timeout_seconds) as response:
                body = response.read().decode("utf-8")
        except error.HTTPError as exc:
            raise RuntimeError(f"HTTP error {exc.code} calling {config.url}") from exc
        except error.URLError as exc:
            raise RuntimeError(f"Network error calling {config.url}: {exc.reason}") from exc

        try:
            return json.loads(body)
        except json.JSONDecodeError as exc:
            raise RuntimeError("API response was not valid JSON") from exc
