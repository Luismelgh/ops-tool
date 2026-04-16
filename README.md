# ops-tool

A modular automation system built in pure Python (no third-party dependencies).

## Project layout

```
ops-tool/
├── agents/            # Reusable agent classes
│   ├── base.py        #   BaseAgent – retry logic, lifecycle, logging
│   └── api_agent.py   #   ApiAgent  – generic HTTP GET + JSON parsing
├── config/            # Central configuration
│   └── settings.py    #   Settings dataclass loaded from env vars
└── scripts/           # Runnable entry-point scripts
    └── fetch_posts.py  #   Fetch posts from JSONPlaceholder (example)
```

## Quick start

No installation required – the project uses only the Python standard library.

```bash
# From the repo root, fetch 5 posts (default)
python scripts/fetch_posts.py

# Limit output and filter by user
python scripts/fetch_posts.py --limit 3 --user-id 1

# Get raw JSON
python scripts/fetch_posts.py --json

# Make the script directly executable (Unix)
chmod +x scripts/fetch_posts.py
./scripts/fetch_posts.py --limit 2
```

## Configuration

All settings are controlled via environment variables with sensible defaults:

| Variable          | Default                                    | Description                        |
|-------------------|--------------------------------------------|------------------------------------|
| `API_BASE_URL`    | `https://jsonplaceholder.typicode.com`     | Base URL for all API requests      |
| `REQUEST_TIMEOUT` | `10`                                       | HTTP timeout in seconds            |
| `MAX_RETRIES`     | `3`                                        | Retry attempts before failing      |
| `RETRY_BACKOFF`   | `1.5`                                      | Exponential back-off multiplier    |
| `LOG_LEVEL`       | `INFO`                                     | `DEBUG` / `INFO` / `WARNING` / `ERROR` |

Example:

```bash
API_BASE_URL=https://api.example.com LOG_LEVEL=DEBUG python scripts/fetch_posts.py
```

## Extending the system

### Add a new agent

```python
# agents/my_agent.py
from agents.base import BaseAgent

class MyAgent(BaseAgent):
    def _execute(self, **kwargs):
        # your logic here
        return result
```

### Add a new script

Create `scripts/my_script.py`, import your agent, and call `agent.run(...)`. The `BaseAgent` base class handles retries and logging automatically.
