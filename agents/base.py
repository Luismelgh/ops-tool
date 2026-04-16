"""
BaseAgent – common lifecycle, logging, and retry logic shared by all agents.
"""

import logging
import time
from abc import ABC, abstractmethod
from typing import Any

from config import settings


class BaseAgent(ABC):
    """Abstract base class every agent must inherit from."""

    def __init__(self, name: str | None = None) -> None:
        self.name = name or self.__class__.__name__
        self.logger = logging.getLogger(self.name)

    # ------------------------------------------------------------------
    # Public interface
    # ------------------------------------------------------------------

    def run(self, *args: Any, **kwargs: Any) -> Any:
        """Entry point – wraps _execute with retry logic."""
        last_exc: Exception | None = None
        for attempt in range(1, settings.max_retries + 1):
            try:
                self.logger.info("Attempt %d/%d", attempt, settings.max_retries)
                result = self._execute(*args, **kwargs)
                self.logger.info("Completed successfully.")
                return result
            except Exception as exc:  # noqa: BLE001
                last_exc = exc
                if attempt < settings.max_retries:
                    wait = settings.retry_backoff * (2 ** (attempt - 1))
                    self.logger.warning(
                        "Error on attempt %d: %s – retrying in %.1fs",
                        attempt,
                        exc,
                        wait,
                    )
                    time.sleep(wait)
                else:
                    self.logger.error("All %d attempts failed.", settings.max_retries)
        raise RuntimeError(f"Agent '{self.name}' failed after all retries") from last_exc

    # ------------------------------------------------------------------
    # Subclass hooks
    # ------------------------------------------------------------------

    @abstractmethod
    def _execute(self, *args: Any, **kwargs: Any) -> Any:
        """Agents implement their core logic here."""
