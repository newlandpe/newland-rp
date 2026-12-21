#!/usr/bin/env python3
"""Build reproducible newland-rp.mcpack, newland-rp.zip, and SHA256SUMS.txt."""

from __future__ import annotations

import hashlib
import json
import os
import shutil
import zipfile
from datetime import datetime, timezone
from pathlib import Path

PACK_ENTRIES = ("manifest.json", "pack_icon.png", "font", "textures", "ui")
DEFAULT_ZIP_EPOCH = (1980, 1, 1, 0, 0, 0)
MIN_ZIP_DATETIME = datetime(1980, 1, 1, 0, 0, 0, tzinfo=timezone.utc)


def resolve_zip_timestamp() -> tuple[int, int, int, int, int, int]:
    raw_epoch = os.environ.get("SOURCE_DATE_EPOCH")
    if not raw_epoch:
        return DEFAULT_ZIP_EPOCH

    dt = datetime.fromtimestamp(int(raw_epoch), tz=timezone.utc)
    if dt < MIN_ZIP_DATETIME:
        dt = MIN_ZIP_DATETIME
    return (dt.year, dt.month, dt.day, dt.hour, dt.minute, dt.second)


def collect_pack_files(root: Path) -> list[Path]:
    files: list[Path] = []
    for entry in PACK_ENTRIES:
        target = root / entry
        if target.is_file():
            files.append(target)
        elif target.is_dir():
            files.extend(p for p in target.rglob("*") if p.is_file())
        else:
            raise FileNotFoundError(f"Missing pack entry: {entry}")

    files.sort(key=lambda p: p.relative_to(root).as_posix())
    return files


def build_archive(root: Path, output_path: Path, files: list[Path]) -> None:
    timestamp = resolve_zip_timestamp()
    with zipfile.ZipFile(
        output_path,
        mode="w",
        compression=zipfile.ZIP_DEFLATED,
        compresslevel=9,
    ) as archive:
        for path in files:
            rel_name = path.relative_to(root).as_posix()
            info = zipfile.ZipInfo(filename=rel_name, date_time=timestamp)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            info.extra = b""
            archive.writestr(info, path.read_bytes())


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> int:
    root = Path(__file__).resolve().parent.parent
    build_dir = root / "build"
    build_dir.mkdir(parents=True, exist_ok=True)

    mcpack_path = build_dir / "newland-rp.mcpack"
    zip_path = build_dir / "newland-rp.zip"
    sums_path = build_dir / "SHA256SUMS.txt"

    files = collect_pack_files(root)
    build_archive(root, mcpack_path, files)
    shutil.copyfile(mcpack_path, zip_path)

    digest = sha256_file(mcpack_path)
    sums_path.write_text(
        f"{digest}  newland-rp.mcpack\n{digest}  newland-rp.zip\n",
        encoding="utf-8",
    )

    manifest = json.loads((root / "manifest.json").read_text(encoding="utf-8"))
    header = manifest["header"]
    version = ".".join(str(part) for part in header["version"])
    size_kib = mcpack_path.stat().st_size / 1024

    summary = (
        "### NewLand Resource Pack Build\n\n"
        "| Pack | Version | UUID | Files | Size | SHA-256 |\n"
        "| --- | --- | --- | --- | --- | --- |\n"
        f"| {header['name']} | {version} | `{header['uuid']}` | {len(files)} | {size_kib:.1f} KiB | `{digest}` |\n"
    )

    step_summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if step_summary:
        with open(step_summary, "a", encoding="utf-8") as fh:
            fh.write(summary)

    print(summary, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
