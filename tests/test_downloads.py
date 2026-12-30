"""Compare the published installers and a clean rebuild with the source files."""
import json
import subprocess
import sys
import unittest
from pathlib import Path
from shutil import copyfile
from tempfile import TemporaryDirectory
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
NAME = "advance-reasoning-chain"
SKILL = f"skills/{NAME}/SKILL.md"
VERSION = json.loads((ROOT / "plugin.json").read_text(encoding="utf-8"))["version"]


class DownloadTests(unittest.TestCase):
    def test_skill_version_and_completion_gate(self):
        skill = (ROOT / SKILL).read_text(encoding="utf-8")
        self.assertIn(f"# Advance Reasoning Chain · {VERSION}", skill.splitlines())
        gate = skill.split("## Execution completion gate", 1)[1].split("## Workflow", 1)[0]
        for state in ("COMPLETED_WITH_EVIDENCE", "BLOCKED_WITH_EVIDENCE", "OUTSTANDING"):
            self.assertIn(f"`{state}`", gate)

    def check_packages(self, root):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        for kind, manifest in (("skill", None), ("chatgpt-plugin", "plugin.json"),
                               ("claude-code-plugin", ".claude-plugin/plugin.json")):
            with self.subTest(package=kind):
                filename = f"arc-{kind}-{VERSION}.zip"
                path = f"packages/{filename}"
                url = ("https://github.com/donaldtuttle/advance-reasoning-chain"
                       f"/releases/download/v{VERSION}/{filename}")
                self.assertIn(f"[{filename}]({url})", readme)
                if manifest:
                    expected = {member: member for member in (manifest, SKILL, "LICENSE")}
                else:
                    expected = {f"{NAME}/LICENSE": "LICENSE", f"{NAME}/SKILL.md": SKILL}
                with ZipFile(root / path) as archive:
                    self.assertIsNone(archive.testzip())
                    self.assertCountEqual(archive.namelist(), expected.keys())
                    for member, source in expected.items():
                        self.assertEqual(archive.read(member), (ROOT / source).read_bytes())

    def test_published_downloads(self):
        self.check_packages(ROOT)

    def test_clean_rebuild(self):
        with TemporaryDirectory() as folder:
            root = Path(folder)
            builder = "scripts/build_packages.py"
            for path in (builder, "plugin.json", ".claude-plugin/plugin.json", SKILL, "LICENSE"):
                (root / path).parent.mkdir(parents=True, exist_ok=True)
                copyfile(ROOT / path, root / path)
            subprocess.run([sys.executable, builder], cwd=root, check=True, capture_output=True)
            self.check_packages(root)
