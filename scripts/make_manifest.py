"""Write SHA256SUMS.txt for all current package files except the manifest itself."""
from hashlib import sha256
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
manifest = ROOT / "SHA256SUMS.txt"
rows = []
for path in sorted(
    p for p in ROOT.rglob("*")
    if p.is_file() and p != manifest and "__pycache__" not in p.parts and p.suffix != ".pyc"
):
    digest = sha256(path.read_bytes()).hexdigest()
    rows.append(f"{digest}  {path.relative_to(ROOT).as_posix()}")
manifest.write_text("\n".join(rows) + "\n", encoding="utf-8")
print(f"Wrote {manifest.name} with {len(rows)} entries.")
