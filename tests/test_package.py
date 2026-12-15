"""Offline checks for the shared skill, manifests and generated upload archives."""
import hashlib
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
MEMBER = f"{NAME}/SKILL.md"
SOURCE = ROOT / "skills" / MEMBER


class PackageTests(unittest.TestCase):
    def test_portable_metadata(self):
        # ARC deliberately keeps a single JSON-quoted description in YAML.
        header, separator, body = SOURCE.read_text(encoding="utf-8").partition("\n---\n")
        self.assertTrue(separator and body.strip())
        start, name, description = header.splitlines()
        self.assertEqual(start, "---")
        self.assertEqual(name, "name: " + NAME)
        self.assertTrue(description.startswith("description: "))
        value = json.loads(description.split(": ", 1)[1])
        self.assertIsInstance(value, str)
        self.assertTrue(value.strip() and len(value) <= 200)
        self.assertNotRegex(value, r"[<>]|NEXT_PROMPT|CHAIN_COMPLETE|Active goal:")

    def test_readme_integrity(self):
        data = SOURCE.read_bytes()
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertTrue(data.endswith(b"\n"))
        self.assertNotIn(b"\r", data)
        self.assertIn(f"{len(data):,} bytes", readme)
        self.assertIn(hashlib.sha256(data).hexdigest(), readme)

    def test_manifests_and_commands(self):
        chatgpt = json.loads((ROOT / "plugin.json").read_text(encoding="utf-8"))
        claude = json.loads((ROOT / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))
        self.assertEqual(chatgpt["name"], NAME)
        self.assertEqual(claude["version"], chatgpt["version"])
        self.assertRegex(claude["version"], r"^\d+\.\d+\.\d+$")
        self.assertRegex(claude["name"], r"^[a-z0-9-]+$")
        self.assertIn(f"/{claude['name']}:{NAME} ", (ROOT / "README.md").read_text(encoding="utf-8"))

    def test_builder_in_clean_directory(self):
        with TemporaryDirectory() as folder:
            root = Path(folder)
            for rel in ("scripts/build_claude_skill.py", "skills/" + MEMBER):
                (root / rel).parent.mkdir(parents=True, exist_ok=True)
                copyfile(ROOT / rel, root / rel)
            subprocess.run([sys.executable, "scripts/build_claude_skill.py"],
                           cwd=root, check=True, stdout=subprocess.PIPE)
            path = root / "dist" / f"{NAME}.zip"
            self.assertEqual(path.read_bytes(), path.with_suffix(".skill").read_bytes())
            with ZipFile(path) as archive:
                self.assertEqual(archive.namelist(), [MEMBER])
                self.assertIsNone(archive.testzip())
                self.assertEqual(archive.read(MEMBER), SOURCE.read_bytes())


if __name__ == "__main__":
    unittest.main()
