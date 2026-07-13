#!/usr/bin/env python3
"""Validate the minimum structure of a standalone webpage delivery."""

from __future__ import annotations

import argparse
from html.parser import HTMLParser
from pathlib import Path


class DeliveryHTMLParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.has_viewport = False
        self.has_heading = False

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        normalized_tag = tag.lower()
        attributes = {key.lower(): (value or "") for key, value in attrs}

        if normalized_tag == "meta" and attributes.get("name", "").lower() == "viewport":
            self.has_viewport = True
        if normalized_tag in {"h1", "h2", "h3", "h4", "h5", "h6"}:
            self.has_heading = True


def validate_delivery(output_dir: Path) -> list[str]:
    if not output_dir.is_dir():
        return ["Output directory does not exist."]

    entry_file = output_dir / "index.html"
    if not entry_file.is_file():
        return ["index.html is missing."]

    parser = DeliveryHTMLParser()
    parser.feed(entry_file.read_text(encoding="utf-8"))

    failures: list[str] = []
    if not parser.has_viewport:
        failures.append("Viewport meta tag is missing.")
    if not parser.has_heading:
        failures.append("Heading is missing.")
    return failures


def main() -> int:
    argument_parser = argparse.ArgumentParser(
        description="Check the minimum structure of a standalone webpage delivery."
    )
    argument_parser.add_argument("output_dir", type=Path)
    args = argument_parser.parse_args()

    failures = validate_delivery(args.output_dir)
    if failures:
        for failure in failures:
            print(f"ERROR: {failure}")
        return 1

    print("Delivery structure is valid.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
