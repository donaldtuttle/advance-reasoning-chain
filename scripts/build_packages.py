"""Build the three upload ZIPs from one skill and the public manifests."""
import json
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
NAME = "advance-reasoning-chain"
SKILL = f"skills/{NAME}/SKILL.md"


def build(output_dir):
    version = json.loads((ROOT / "plugin.json").read_text(encoding="utf-8"))["version"]
    claude = ".claude-plugin/plugin.json"
    if json.loads((ROOT / claude).read_text(encoding="utf-8"))["version"] != version:
        raise ValueError("The plugin versions differ")
    if f"# Advance Reasoning Chain · {version}" not in (ROOT / SKILL).read_text(encoding="utf-8").splitlines():
        raise ValueError("The skill and plugin versions differ")
    output_dir.mkdir(parents=True, exist_ok=True)
    layouts = {
        "skill": {f"{NAME}/SKILL.md": SKILL, f"{NAME}/LICENSE": "LICENSE"},
        "chatgpt-plugin": {"plugin.json": "plugin.json", SKILL: SKILL, "LICENSE": "LICENSE"},
        "claude-code-plugin": {claude: claude, SKILL: SKILL, "LICENSE": "LICENSE"},
    }
    outputs = []
    for kind, entries in layouts.items():
        path = output_dir / f"arc-{kind}-{version}.zip"
        with ZipFile(path, "w") as archive:
            for member, source in entries.items():
                info = ZipInfo(member, date_time=(1980, 1, 1, 0, 0, 0))
                info.create_system = 3
                info.external_attr = 0o100644 << 16
                archive.writestr(info, (ROOT / source).read_bytes(), compress_type=ZIP_DEFLATED)
        outputs.append(path)
    return outputs


if __name__ == "__main__":
    for output in build(ROOT / "packages"):
        print(output)
