#!/usr/bin/env python3
"""Unified CLI runner for the ENERGY ENGINEERING ACADEMY opaque-box E2E suite."""

from __future__ import annotations

import argparse
import os
import subprocess
import sys
from pathlib import Path

E2E_DIR = Path(__file__).resolve().parent
PYTEST_INI = E2E_DIR / "pytest.ini"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Run ENERGY ENGINEERING ACADEMY opaque-box E2E tests (Tiers 1-4)."
    )
    parser.add_argument(
        "--tier",
        choices=("all", "1", "2", "3", "4"),
        default="all",
        help="Test tier to execute (default: all).",
    )
    parser.add_argument(
        "--api-url",
        default=None,
        help="Override EEA_API_BASE_URL (e.g. http://localhost:8000/api/v1).",
    )
    parser.add_argument(
        "--web-url",
        default=None,
        help="Override EEA_WEB_BASE_URL (e.g. http://localhost:5173).",
    )
    parser.add_argument(
        "--collect-only",
        action="store_true",
        help="Collect tests without executing them.",
    )
    parser.add_argument(
        "--no-browser",
        action="store_true",
        help="Exclude tests marked with @pytest.mark.browser.",
    )
    return parser


def build_marker_expression(tier: str, no_browser: bool) -> str | None:
    parts: list[str] = []
    if tier != "all":
        parts.append(f"tier{tier}")
    if no_browser:
        parts.append("not browser")
    if not parts:
        return None
    return " and ".join(parts)


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args, extra_args = parser.parse_known_args(argv)

    env = os.environ.copy()
    if args.api_url:
        env["EEA_API_BASE_URL"] = args.api_url
    if args.web_url:
        env["EEA_WEB_BASE_URL"] = args.web_url

    cmd = [
        sys.executable,
        "-m",
        "pytest",
        "-c",
        str(PYTEST_INI),
        str(E2E_DIR),
    ]

    marker_expr = build_marker_expression(args.tier, args.no_browser)
    if marker_expr:
        cmd.extend(["-m", marker_expr])

    if args.collect_only:
        cmd.append("--collect-only")

    if extra_args:
        cmd.extend(extra_args)

    completed = subprocess.run(cmd, env=env, check=False)
    return completed.returncode


if __name__ == "__main__":
    raise SystemExit(main())
