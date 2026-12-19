"""Optional upgrade archives for Windows HIP releases with identical runtime files."""
from __future__ import annotations

import hashlib
import json
import shutil
import zipfile
from pathlib import Path, PurePosixPath

from .transfer import sha256_file

PAYLOAD = ("BUILD.json", "strata-poly.exe")
MANIFEST = "DELTA.json"
MANIFEST_LIMIT = 1 << 20


def asset_name(full: str) -> str:
    return full.removesuffix(".zip") + ".delta.zip"


def _safe_member(name: str) -> bool:
    path = PurePosixPath(name)
    return (bool(path.parts) and path.as_posix() == name and not path.is_absolute()
            and not path.parts[0].startswith(".")
            and all(part not in (".", "..") and not any(c in part for c in "\\:") for part in path.parts))


def _files(archive: zipfile.ZipFile) -> set[str]:
    names = [info.filename for info in archive.infolist() if not info.is_dir()]
    if len(names) != len({name.casefold() for name in names}) or not all(map(_safe_member, names)):
        raise ValueError(f"invalid member list in {archive.filename}")
    return set(names)


def _digest(archive: zipfile.ZipFile, name: str) -> str:
    digest = hashlib.sha256()
    with archive.open(name) as file:
        for block in iter(lambda: file.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def _build(archive: zipfile.ZipFile) -> dict:
    with archive.open("BUILD.json") as file:
        return json.load(file)


def make_delta(previous: Path, target: Path, output: Path) -> None:
    """Write a delta when both full archives have the same Windows HIP runtime."""
    if output.resolve() in (previous.resolve(), target.resolve()):
        raise ValueError("the delta must be written to a different file")
    with zipfile.ZipFile(previous) as old, zipfile.ZipFile(target) as new:
        before, after = _build(old), _build(new)
        for build in (before, after):
            if (build.get("source"), build.get("backend"), build.get("platform")) != ("release-hip", "hip", "windows-x64"):
                raise ValueError("two full Windows HIP release archives are required")
        if (before["family"], before["archs"]) != (after["family"], after["archs"]):
            raise ValueError("the archives target different GPU families or architectures")
        full = _files(new)
        if not set(PAYLOAD) <= full or _files(old) != full or "strata_kq.dll" in full:
            raise ValueError("the full archives have different file layouts")
        unchanged = {}
        for name in sorted(full.difference(PAYLOAD)):
            digest = _digest(new, name)
            if _digest(old, name) != digest:
                raise ValueError(f"the full archive is needed because {name} changed")
            unchanged[name] = digest
        if "rocm/bin/amdhip64_7.dll" not in unchanged:
            raise ValueError("the archived HIP runtime is missing")
        manifest = json.dumps({"version": 1, "previous": {name: _digest(old, name) for name in PAYLOAD},
                               "unchanged": unchanged})
        if len(manifest.encode()) > MANIFEST_LIMIT:
            raise ValueError("the delta manifest is too large")
        with zipfile.ZipFile(output, "x", compression=zipfile.ZIP_DEFLATED) as delta:
            delta.writestr(MANIFEST, manifest)
            for name in PAYLOAD:
                with new.open(name) as src, delta.open(name, "w") as dst:
                    shutil.copyfileobj(src, dst)


def stage(z: Path, installed: Path, staging: Path) -> None:
    """Check the installed files against an already verified delta before staging replacements."""
    with zipfile.ZipFile(z) as archive:
        if _files(archive) != {*PAYLOAD, MANIFEST} or archive.getinfo(MANIFEST).file_size > MANIFEST_LIMIT:
            raise ValueError("unexpected files in the Windows HIP delta")
        with archive.open(MANIFEST) as file:
            manifest = json.load(file)
        if manifest["version"] != 1:
            raise ValueError("unknown Windows HIP delta format")
        files = manifest["unchanged"]
        if not isinstance(files, dict) or "rocm/bin/amdhip64_7.dll" not in files:
            raise ValueError("the delta is missing its HIP runtime inventory")
        if any(sha256_file(installed / name) != manifest["previous"][name] for name in PAYLOAD):
            raise ValueError("the delta was built for a different installed engine")
        expected = {name for name in files if name.startswith("rocm/")}
        actual = {p.relative_to(installed).as_posix() for p in (installed / "rocm").rglob("*") if p.is_file()}
        if actual != expected:
            raise ValueError("the installed HIP runtime layout has changed")
        root_dlls = {name for name in files if "/" not in name and name.lower().endswith(".dll")}
        if {p.name for p in installed.glob("*.dll")} != root_dlls:
            raise ValueError("the DLLs beside the installed engine have changed")
        root = installed.resolve()
        for name, digest in files.items():
            if not _safe_member(name) or name in PAYLOAD:
                raise ValueError("invalid unchanged file in the delta")
            path = installed / name
            if not path.resolve().is_relative_to(root):
                raise ValueError("the installed HIP runtime points outside the installation")
            if sha256_file(path) != digest:
                raise ValueError(f"the delta cannot reuse {name}")
        staging.mkdir()
        for name in PAYLOAD:
            with archive.open(name) as src, (staging / name).open("wb") as dst:
                shutil.copyfileobj(src, dst)
