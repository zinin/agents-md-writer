"""Plugin manifests: Claude Code (also read by Codex and Grok) and Antigravity."""
import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CLAUDE = ROOT / ".claude-plugin" / "plugin.json"
AGY = ROOT / ".antigravity-plugin" / "plugin.json"
SHARED = ("name", "version", "displayName", "description", "author", "repository", "license", "keywords")


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


class ManifestTest(unittest.TestCase):
    def test_claude_manifest_names_the_renamed_plugin(self):
        manifest = load(CLAUDE)
        self.assertEqual(manifest["name"], "agents-md-writer")
        self.assertEqual(manifest["displayName"], "AGENTS.md Writer")
        self.assertEqual(manifest["repository"], "https://github.com/zinin/agents-md-writer")
        self.assertEqual(manifest["keywords"],
                         ["agent-skills", "agents-md", "documentation", "rules", "memory"])

    def test_antigravity_manifest_mirrors_the_claude_manifest(self):
        claude, agy = load(CLAUDE), load(AGY)
        self.assertEqual(agy["$schema"], "https://antigravity.google/schemas/v1/plugin.json")
        for key in SHARED:
            with self.subTest(key=key):
                self.assertEqual(agy[key], claude[key])
        self.assertLessEqual(set(agy), set(SHARED) | {"$schema"})

    def test_no_other_manifests(self):
        # Codex and Grok read .claude-plugin/plugin.json. A root plugin.json would win over it
        # in Grok, and a catalog file under .agents/ would hide the neighbours.
        for extra in ("plugin.json", ".codex-plugin", ".agents", "hooks.json", "hooks"):
            with self.subTest(extra=extra):
                self.assertFalse((ROOT / extra).exists(), f"unexpected {extra}")


@unittest.skipUnless(shutil.which("agy"), "agy is not installed")
class AgyValidateTest(unittest.TestCase):
    def test_agy_accepts_the_plugin(self):
        run = subprocess.run(["agy", "plugin", "validate", "--json", str(ROOT)],
                             capture_output=True, text=True, timeout=120)
        self.assertEqual(run.returncode, 0, run.stderr or run.stdout)
        report = json.loads(run.stdout)
        errors = [f for f in report.get("findings", []) if f.get("severity") == "error"]
        self.assertEqual(errors, [])
        self.assertEqual(report["components"]["skills"], 1)


if __name__ == "__main__":
    unittest.main()
