"""deskcapsule — a zip another machine can resume."""
from __future__ import annotations

import json
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile


def pack(dest: Path, cwd: str, commands: list[str], url: str, next_step: str) -> Path:
    if not cwd.strip() or not next_step.strip():
        raise ValueError("cwd and next_step required")
    if not (url.startswith("https://") or url.startswith("http://")):
        raise ValueError("absolute http url required")
    if any(not command.strip() for command in commands):
        raise ValueError("blank command")
    manifest = {"cwd": cwd, "commands": list(commands), "url": url, "next_step": next_step}
    dest.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(dest, "w", compression=ZIP_DEFLATED) as archive:
        archive.writestr("manifest.json", json.dumps(manifest, indent=2))
    return dest


def unpack(path: Path) -> dict:
    with ZipFile(path) as archive:
        names = archive.namelist()
        if names != ["manifest.json"]:
            raise ValueError("capsule must contain only manifest.json")
        return json.loads(archive.read("manifest.json").decode("utf-8"))
