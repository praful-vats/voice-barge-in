"""Export this research checkpoint with per-file integrity verification."""
import argparse
import hashlib
import json
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile


ROOT = Path(__file__).resolve().parents[1]
EXCLUDED = {".git", ".venv", "__pycache__", "node_modules", ".uv-cache"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    target = args.output.resolve()
    if target.is_relative_to(ROOT):
        parser.error("Choose an output path outside the project directory.")
    source = sorted(
        p for p in ROOT.rglob("*")
        if p.is_file() and not EXCLUDED.intersection(p.relative_to(ROOT).parts)
        and p.suffix != ".pyc"
    )
    if not any(p.name == "sessions.csv.gz" for p in source):
        raise RuntimeError("Missing recorded session rows")
    members = {}
    with ZipFile(target, "x", compression=ZIP_DEFLATED) as archive:
        for p in source:
            name = ROOT.name + "/" + p.relative_to(ROOT).as_posix()
            data = p.read_bytes()
            members[name] = hashlib.sha256(data).hexdigest()
            archive.writestr(name, data)
        archive.writestr("CHECKSUMS.json", json.dumps(members, sort_keys=True, indent=2))
    with ZipFile(target) as archive:
        checks = json.loads(archive.read("CHECKSUMS.json"))
        if set(archive.namelist()) != set(checks) | {"CHECKSUMS.json"}:
            raise RuntimeError("Archive membership mismatch")
        for name, expected in checks.items():
            if hashlib.sha256(archive.read(name)).hexdigest() != expected:
                raise RuntimeError(f"Checksum mismatch: {name}")
    print(f"Verified {len(members)} files: {target}")


if __name__ == "__main__":
    main()
