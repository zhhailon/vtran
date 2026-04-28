"""Command line interface for vtran."""

from __future__ import annotations

import argparse


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="vtran",
        description="Create transcript files for YouTube and Bilibili videos.",
    )
    parser.add_argument("url", nargs="?", help="YouTube or Bilibili video URL.")
    parser.add_argument(
        "-o",
        "--output",
        help="Output transcript path, for example transcript.srt.",
    )
    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    if not args.url:
        parser.print_help()
        return

    raise SystemExit("Transcript generation is not implemented yet.")
