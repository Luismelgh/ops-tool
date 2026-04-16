#!/usr/bin/env python3
"""Run a configurable external API call from the terminal."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from agents.http_agent import APIRequestConfig, HTTPAgent


def load_config(path: Path) -> APIRequestConfig:
    with path.open("r", encoding="utf-8") as config_file:
        raw = json.load(config_file)
    return APIRequestConfig(**raw)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Call external API from config")
    parser.add_argument(
        "--config",
        type=Path,
        default=PROJECT_ROOT / "config" / "api_config.json",
        help="Path to JSON config file",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    config = load_config(args.config)
    agent = HTTPAgent()

    try:
        response = agent.call(config)
    except RuntimeError as exc:
        print(f"API call failed: {exc}", file=sys.stderr)
        return 1

    print(json.dumps(response, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
