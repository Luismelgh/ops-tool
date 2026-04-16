"""Core API automation agent."""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


@dataclass(frozen=True)
class APIConfig:
    """Serializable API configuration used by automation scripts."""

    url: str
    timeout_seconds: int = 10

    @classmethod
    def from_file(cls, path: Path) -> "APIConfig":
        raw = json.loads(path.read_text(encoding="utf-8"))
        return cls(
            url=raw["url"],
            timeout_seconds=int(raw.get("timeout_seconds", 10)),
        )


class APIAgent:
    """Simple agent that fetches data from an external API endpoint."""

    def __init__(self, config: APIConfig) -> None:
        self.config = config

    def fetch(self) -> str:
        request = Request(
            self.config.url,
            headers={
                "Accept": "application/json",
                "User-Agent": "ops-tool-automation-agent/1.0",
            },
        )
        with urlopen(request, timeout=self.config.timeout_seconds) as response:
            return response.read().decode("utf-8")

    def run(self) -> int:
        try:
            payload = self.fetch()
            print("API call successful.")
            print(payload)
            return 0
        except HTTPError as exc:
            print(f"API request failed with status {exc.code}: {exc.reason}")
            return 1
        except URLError as exc:
            print(f"Network error while reaching API: {exc.reason}")
            return 1
