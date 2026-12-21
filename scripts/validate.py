#!/usr/bin/env python3
"""Validate Minecraft Bedrock Edition resource pack structure, JSON, and PNG assets."""

from __future__ import annotations

import json
import re
import struct
import sys
from pathlib import Path

COMMENT_RE = re.compile(r"^\s*//.*$", re.MULTILINE)
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
REQUIRED_HEADER_KEYS = ("name", "uuid", "version", "min_engine_version")


def validate_manifest(root: Path) -> None:
    manifest_path = root / "manifest.json"
    if not manifest_path.is_file():
        raise ValueError("manifest.json is missing")

    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    if manifest.get("format_version") != 2:
        raise ValueError("manifest.json format_version must be 2")

    header = manifest.get("header")
    if not isinstance(header, dict):
        raise ValueError("manifest.json header must be an object")

    for key in REQUIRED_HEADER_KEYS:
        if not header.get(key):
            raise ValueError(f"manifest.header.{key} is missing")

    modules = manifest.get("modules")
    if not isinstance(modules, list) or not any(
        isinstance(module, dict) and module.get("type") == "resources"
        for module in modules
    ):
        raise ValueError("manifest.json must contain a resources module")


def validate_json_files(root: Path) -> int:
    json_files = sorted(
        list((root / "ui").rglob("*.json"))
        + list((root / "textures").rglob("*.json"))
    )
    for path in json_files:
        cleaned = COMMENT_RE.sub("", path.read_text(encoding="utf-8"))
        try:
            json.loads(cleaned)
        except json.JSONDecodeError as exc:
            rel = path.relative_to(root).as_posix()
            raise ValueError(f"invalid JSON in {rel}: {exc}") from exc
    return len(json_files)


def validate_png_files(root: Path) -> int:
    png_files = [root / "pack_icon.png"] + sorted(
        list((root / "font").rglob("*.png"))
        + list((root / "textures").rglob("*.png"))
    )
    for path in png_files:
        rel = path.relative_to(root).as_posix()
        if not path.is_file():
            raise ValueError(f"missing PNG file: {rel}")

        data = path.read_bytes()
        if len(data) < 24 or data[:8] != PNG_SIGNATURE:
            raise ValueError(f"invalid PNG signature: {rel}")
        if data[12:16] != b"IHDR":
            raise ValueError(f"missing IHDR chunk: {rel}")

        width, height = struct.unpack(">II", data[16:24])
        if width <= 0 or height <= 0:
            raise ValueError(f"invalid PNG dimensions: {rel} ({width}x{height})")

        if path.parent == root / "font" and path.name.startswith("glyph_"):
            if width % 16 != 0 or height % 16 != 0:
                raise ValueError(
                    f"glyph sheet dimensions must be divisible by 16: {rel} ({width}x{height})"
                )
    return len(png_files)


def main() -> int:
    root = Path(__file__).resolve().parent.parent
    try:
        validate_manifest(root)
        json_count = validate_json_files(root)
        png_count = validate_png_files(root)
    except ValueError as exc:
        print(f"Validation failed: {exc}", file=sys.stderr)
        return 1

    print(
        f"Validated manifest.json, {json_count} JSON files, and {png_count} PNG files."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
