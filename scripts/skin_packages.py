"""Build reproducible reviewed data archives. Publishing is a separate operation."""

from __future__ import annotations
import hashlib
import io
import json
from pathlib import Path
import re
import zipfile

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
HOST = "https://github.com/skyti1437/Warframe-SDJK-Skins/releases/download"
LOCK = Path("presentation/resources/asset_packs.json")
LAYOUTS = {"panels", "bands", "compact"}


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def encode(value):
    return (json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True) + "\n").encode()


def archive(files):
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", compression=zipfile.ZIP_STORED) as z:
        for path, data in sorted(files.items()):
            info = zipfile.ZipInfo(path, (2026, 1, 1, 0, 0, 0))
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            z.writestr(info, data)
    return buffer.getvalue()


def build_skins(root=ROOT):
    directory = root / "skins"
    known = {"CREDITS.md"}
    locks = []
    releases = {}
    for path in sorted(directory.glob("*/skin.json")):
        known.add(path.relative_to(directory).as_posix())
        spec = json.loads(path.read_bytes())
        key, version = spec["id"], spec["version"]
        if (
            key != path.parent.name
            or not re.fullmatch(r"[a-z]{1,16}", key)
            or spec["layout"] not in LAYOUTS
            or not re.fullmatch(r"\d+\.\d+\.\d+", version)
            or spec["skin_api"] != 1
            or spec["schema"] != 1
        ):
            raise ValueError(f"Invalid skin {key}")
        files = {"skin.json": encode(spec), "CREDITS.md": (directory / "CREDITS.md").read_bytes()}
        for folder in spec["icons"]:
            if folder not in {"menu", "void_icons", "factions"}:
                raise ValueError("Unknown icon directory")
            for item in sorted((directory / "shared" / folder).glob("*.png")):
                if not re.fullmatch(r"[A-Za-z0-9_-]{1,60}\.png", item.name):
                    raise ValueError("Invalid icon name")
                raw = item.read_bytes()
                with Image.open(io.BytesIO(raw)) as im:
                    if im.format != "PNG" or im.width > 1024 or im.height > 1024 or im.is_animated:
                        raise ValueError(item.name)
                    im.verify()
                known.add(item.relative_to(directory).as_posix())
                files[folder + "/" + item.name] = raw
        packed = archive(files)
        if len(packed) > 2_000_000:
            raise ValueError("Skin archive too large")
        name = f"skin-{key}-{version}.zip"
        releases[name] = packed
        locks.append(
            {
                "kind": "skin",
                "pack_id": f"skin-{key}",
                "version": version,
                "schema": 1,
                "min_plugin_version": "1.6.0",
                "base_fingerprints": {},
                "download_urls": [f"{HOST}/skin-{key}-v{version}/{name}"],
                "archive_sha256": digest(packed),
                "archive_max_bytes": len(packed),
                "extracted_max_bytes": sum(map(len, files.values())),
                "files": [{"path": p, "sha256": digest(b)} for p, b in sorted(files.items())],
            }
        )
    unexpected = {
        p.relative_to(directory).as_posix()
        for p in directory.rglob("*")
        if p.is_symlink() or p.is_file() and p.name != ".DS_Store"
    } - known
    if unexpected or not locks or any(p.is_symlink() for p in directory.rglob("*")):
        raise ValueError(f"Unexpected skin source: {sorted(unexpected)}")
    return encode({"schema": 1, "packs": locks}), releases


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--update-lock", action="store_true")
    mode.add_argument("--verify", action="store_true")
    args = parser.parse_args()
    lock, zips = build_skins()
    source = ROOT / "manifest.json"
    destination = source if source.is_file() else ROOT / LOCK
    if args.update_lock:
        destination.parent.mkdir(exist_ok=True, parents=True)
        destination.write_bytes(lock)
    if lock != destination.read_bytes():
        raise SystemExit("Review the changed skin digest and update the lock.")
    if args.verify:
        directory = ROOT / "packs"
        if set(zips) != {item.name for item in directory.iterdir()} or any(
            (directory / k).is_symlink() or (directory / k).read_bytes() != data
            for k, data in zips.items()
        ):
            raise SystemExit("Pack inventory or byte mismatch")
    for item, data in zips.items():
        print(item, len(data), digest(data))
