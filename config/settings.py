"""
Central configuration loaded from environment variables with fallback defaults.
Override any value by setting the corresponding env var before running a script.
"""

import os
from dataclasses import dataclass, field


@dataclass
class Settings:
    # Network
    api_base_url: str = field(
        default_factory=lambda: os.getenv(
            "API_BASE_URL", "https://jsonplaceholder.typicode.com"
        )
    )
    request_timeout: int = field(
        default_factory=lambda: int(os.getenv("REQUEST_TIMEOUT", "10"))
    )

    # Retry behaviour
    max_retries: int = field(
        default_factory=lambda: int(os.getenv("MAX_RETRIES", "3"))
    )
    retry_backoff: float = field(
        default_factory=lambda: float(os.getenv("RETRY_BACKOFF", "1.5"))
    )

    # Logging
    log_level: str = field(
        default_factory=lambda: os.getenv("LOG_LEVEL", "INFO").upper()
    )


settings = Settings()
