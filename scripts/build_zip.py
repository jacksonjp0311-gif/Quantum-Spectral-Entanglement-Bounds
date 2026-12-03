"""Create and verify a deterministic ZIP of the complete versioned folder."""
from __future__ import annotations

from hashlib import sha256
from pathlib import Path
import zipfile

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT.parent / f"{ROOT.name}.zip"
MANIFEST = ROOT / "SHA256SUMS.txt"


def package_files():
    return sorted(
        path for path in ROOT.rglob("*")
        if path.is_file() and "__pycache__" not in path.parts and path.suffix != ".pyc"
    )


def verify_manifest(files):
    if not MANIFEST.is_file():
        raise FileNotFoundError("Run scripts/make_manifest.py before scripts/build_zip.py.")
    expected = {}
    for line in MANIFEST.read_text(encoding="utf-8").splitlines():
        digest, relative = line.split("  ", 1)
        expected[relative] = digest
    actual_paths = {path.relative_to(ROOT).as_posix() for path in files if path != MANIFEST}
    if set(expected) != actual_paths:
        raise ValueError("SHA256SUMS.txt does not cover exactly the current package files.")
    for path in files:
        if path == MANIFEST:
            continue
        relative = path.relative_to(ROOT).as_posix()
        if sha256(path.read_bytes()).hexdigest() != expected[relative]:
            raise ValueError(f"Manifest digest mismatch: {relative}")


def main():
    files = package_files()
    verify_manifest(files)
    with zipfile.ZipFile(OUTPUT, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for path in files:
            relative = path.relative_to(ROOT).as_posix()
            info = zipfile.ZipInfo(f"{ROOT.name}/{relative}", date_time=(2026, 12, 3, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.create_system = 3
            archive.writestr(info, path.read_bytes(), compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)
    with zipfile.ZipFile(OUTPUT) as archive:
        corrupt = archive.testzip()
        if corrupt is not None:
            raise ValueError(f"ZIP CRC check failed for {corrupt}")
        if len(archive.namelist()) != len(files):
            raise ValueError("ZIP member count does not match package file count.")
    print(f"Created {OUTPUT}")
    print(f"Files: {len(files)}")
    print(f"Bytes: {OUTPUT.stat().st_size}")
    print(f"SHA256: {sha256(OUTPUT.read_bytes()).hexdigest()}")


if __name__ == "__main__":
    main()
