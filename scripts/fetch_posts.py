#!/usr/bin/env python3
# Run directly:  python3 scripts/fetch_posts.py [--limit N] [--user-id ID] [--json]
"""
fetch_posts.py – CLI script that calls the JSONPlaceholder /posts endpoint.

Usage
-----
    python scripts/fetch_posts.py [--limit N] [--user-id ID] [--json]

Options
    --limit N      Print at most N posts (default: 5)
    --user-id ID   Filter posts by userId
    --json         Print raw JSON instead of a formatted summary

Environment
-----------
    API_BASE_URL     Override the base URL (default: https://jsonplaceholder.typicode.com)
    REQUEST_TIMEOUT  Seconds before giving up (default: 10)
    LOG_LEVEL        DEBUG | INFO | WARNING | ERROR  (default: INFO)
"""

import argparse
import json
import logging
import sys

# ---------------------------------------------------------------------------
# Allow running from the repo root:  python scripts/fetch_posts.py
# ---------------------------------------------------------------------------
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from config import settings
from agents import ApiAgent


def configure_logging() -> None:
    logging.basicConfig(
        level=getattr(logging, settings.log_level, logging.INFO),
        format="%(asctime)s  %(name)-20s  %(levelname)-8s  %(message)s",
        datefmt="%H:%M:%S",
    )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Fetch posts from the JSONPlaceholder API."
    )
    parser.add_argument(
        "--limit",
        type=int,
        default=5,
        metavar="N",
        help="Maximum number of posts to display (default: 5)",
    )
    parser.add_argument(
        "--user-id",
        type=int,
        default=None,
        metavar="ID",
        help="Filter results to posts by this userId",
    )
    parser.add_argument(
        "--json",
        dest="raw_json",
        action="store_true",
        help="Print raw JSON output",
    )
    return parser.parse_args()


def display_posts(posts: list[dict], limit: int, raw_json: bool) -> None:
    posts = posts[:limit]

    if raw_json:
        print(json.dumps(posts, indent=2))
        return

    print(f"\n{'─' * 60}")
    print(f"  Showing {len(posts)} post(s)")
    print(f"{'─' * 60}")
    for post in posts:
        print(f"\n[#{post['id']}]  User {post['userId']}")
        print(f"  Title : {post['title']}")
        print(f"  Body  : {post['body'][:80].replace(chr(10), ' ')}…")
    print(f"\n{'─' * 60}\n")


def main() -> None:
    configure_logging()
    args = parse_args()

    params: dict = {}
    if args.user_id is not None:
        params["userId"] = args.user_id

    agent = ApiAgent(endpoint="posts")

    try:
        posts = agent.run(**params)
    except RuntimeError as exc:
        logging.error("Failed to fetch posts: %s", exc)
        sys.exit(1)

    if not isinstance(posts, list) or not posts:
        logging.warning("No posts returned.")
        sys.exit(0)

    display_posts(posts, limit=args.limit, raw_json=args.raw_json)


if __name__ == "__main__":
    main()
