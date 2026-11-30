"""Repository docs: installation, the rename and the release rules."""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
# The shorter name collides with Claude Code's built-in cc-plugin-agents-md.
SHORT_NAME = re.compile(r"(?<![\w-])agents-md(?=[@:`]|--v)|zinin/agents-md(?![-\w])"
                        r"|install agents-md(?![-\w])|^# agents-md(?![-\w])", re.M)


def flat(name):
    return " ".join((ROOT / name).read_text(encoding="utf-8").split())


class DocsTest(unittest.TestCase):
    def assert_phrases(self, name, phrases):
        text = flat(name)
        for phrase in phrases:
            with self.subTest(file=name, phrase=phrase):
                self.assertIn(phrase, text)

    def test_readme_installs_in_four_agents(self):
        self.assert_phrases("README.md", [
            "# agents-md-writer",
            "/plugin install agents-md-writer@zinin",
            "grok plugin install agents-md-writer --trust",
            "agy plugin install https://github.com/zinin/agents-md-writer",
            "codex plugin add agents-md-writer@zinin",
            "/agents-md-writer:agents-md-writer",
            "$agents-md-writer:agents-md-writer",
        ])

    def test_readme_explains_the_move_from_claude_md(self):
        self.assert_phrases("README.md", [
            "## Moving from claude-md",
            "claude plugin install agents-md-writer@zinin",
            "claude plugin uninstall claude-md@zinin",
            "project_doc_fallback_filenames",
            "serejaris/personal-corp-os",
        ])
        self.assertNotIn("diff against", flat("README.md"))

    def test_readme_moves_grok_only_installs(self):
        self.assert_phrases("README.md", ["grok plugin uninstall claude-md --confirm"])

    def test_changelog_records_what_was_removed(self):
        text = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
        newer = text.split("## [0.17.0]")[0]
        self.assertIn("### Removed", newer)
        self.assertIn("claudeMdExcludes", newer)

    def test_changelog_records_the_rename(self):
        text = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
        self.assertIn("All notable changes to agents-md-writer", text)
        newer = text.split("## [0.17.0]")[0]  # Unreleased now, a version after the release
        self.assertIn("## [", newer)
        self.assertIn("Renamed `claude-md` to `agents-md-writer`", newer)

    def test_repo_instructions_cover_agy_and_both_manifests(self):
        self.assert_phrases("AGENTS.md", [
            "# agents-md-writer (plugin source)",
            "agy plugin validate .",
            'agy plugin install "$PWD"',
            "agy plugin uninstall agents-md-writer",
            "grok plugin uninstall agents-md-writer --confirm",
            ".antigravity-plugin/plugin.json",
            "agents-md-writer--vX.Y.Z",
            "python3 -m unittest discover -s tests",
        ])

    def test_no_trace_of_the_shorter_name(self):
        shipped = [ROOT / name for name in ("README.md", "CHANGELOG.md", "AGENTS.md")]
        for path in shipped + sorted((ROOT / "skills").rglob("*.md")):
            with self.subTest(file=path.name):
                found = SHORT_NAME.search(path.read_text(encoding="utf-8"))
                self.assertIsNone(found, found and found.group(0))

    def test_stale_claude_only_claim_is_gone(self):
        for name in ("README.md", "AGENTS.md"):
            self.assertNotIn("Claude Code reads `CLAUDE.md`, not `AGENTS.md`", flat(name))


if __name__ == "__main__":
    unittest.main()
