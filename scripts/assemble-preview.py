"""Reassemble the published installer bytes without rebuilding or modifying the app."""
from pathlib import Path
import hashlib
import json


def assemble(root: Path) -> Path:
    source = root / "release-assets/v0.2.16"
    manifest = json.loads((source / "manifest.json").read_text())
    output = root / "release-output"
    output.mkdir(exist_ok=True)
    filename = manifest["filename"]
    if Path(filename).name != filename or not filename.endswith(".apk"):
        raise ValueError("Invalid installer name")
    target = output / filename
    digest = hashlib.sha256()
    size = 0
    try:
        with target.open("wb") as stream:
            for part in manifest["parts"]:
                name = part["name"]
                if Path(name).name != name:
                    raise ValueError("Invalid part name")
                data = (source / name).read_bytes()
                if len(data) != part["size"] or hashlib.sha256(data).hexdigest() != part["sha256"]:
                    raise ValueError("Installer part checksum mismatch")
                stream.write(data)
                digest.update(data)
                size += len(data)
        if size != manifest["size"] or digest.hexdigest() != manifest["sha256"]:
            raise ValueError("Installer checksum mismatch")
    except Exception:
        target.unlink(missing_ok=True)
        raise
    (output / "SHA256SUMS.txt").write_text(f"{digest.hexdigest()}  {filename}\n")
    return target


if __name__ == "__main__":
    path = assemble(Path(__file__).resolve().parents[1])
    print(f"Verified installer: {path.name} ({path.stat().st_size} bytes)")
