#!/usr/bin/env python3
"""CLI entrypoint for running the API automation agent."""

from __future__ import annotations

import argparse
from pathlib import Path
import sys


def resolve_default_config() -> Path:
    project_root = Path(__file__).resolve().parent.parent
    return project_root / "config" / "api.json"


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Run the modular API automation agent.",
    )
    parser.add_argument(
        "--config",
        type=Path,
        default=resolve_default_config(),
        help="Path to the API config JSON file.",
    )
    args = parser.parse_args()

    if not args.config.exists():
        print(f"Config file not found: {args.config}")
        return 1

    project_root = Path(__file__).resolve().parent.parent
    if str(project_root) not in sys.path:
        sys.path.insert(0, str(project_root))

    from agents.api_agent import APIAgent, APIConfig

    config = APIConfig.from_file(args.config)
    agent = APIAgent(config)
    return agent.run()


if __name__ == "__main__":
    raise SystemExit(main())
