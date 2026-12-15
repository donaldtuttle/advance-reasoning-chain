#!/usr/bin/env python3
"""Package the canonical ARC file for Claude, with .skill and .zip extensions."""
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
NAME = "advance-reasoning-chain"
MEMBER = f"{NAME}/SKILL.md"
SOURCE = ROOT / "skills" / MEMBER


def build(output_dir):
    """Write the same archive bytes for both extensions, independent of checkout time."""
    data = SOURCE.read_bytes()
    output_dir.mkdir(parents=True, exist_ok=True)
    skill = output_dir / f"{NAME}.skill"
    entry = ZipInfo(MEMBER, date_time=(1980, 1, 1, 0, 0, 0))
    entry.create_system = 3
    entry.external_attr = 0o100644 << 16
    with ZipFile(skill, "w") as archive:
        archive.writestr(entry, data, compress_type=ZIP_DEFLATED)
    zip_path = skill.with_suffix(".zip")
    zip_path.write_bytes(skill.read_bytes())
    return skill, zip_path


if __name__ == "__main__":
    for path in build(ROOT / "dist"):
        print(path)
