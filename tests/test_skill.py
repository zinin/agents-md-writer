"""The agents-md-writer skill: one agent-neutral text for the AGENTS.md layout."""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "agents-md-writer" / "SKILL.md"

TABLE_RULE = ("Before reading or editing a file, or starting a task, that matches a row below, "
              "read the rule file listed for it.")


def flat(text):
    """The text on one line, so a phrase check does not depend on line wrapping."""
    return " ".join(text.split())


def sections(text):
    """Bodies of the level-2 headings that are not inside a code fence."""
    found, title, fenced = {}, None, False
    for line in text.splitlines():
        if line.startswith("```"):
            fenced = not fenced
        if line.startswith("## ") and not fenced:
            title = line[3:].strip()
            found[title] = []
        elif title is not None:
            found[title].append(line)
    return {name: "\n".join(body) for name, body in found.items()}


class SkillTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.text = SKILL.read_text(encoding="utf-8")
        cls.flat = flat(cls.text)
        cls.sections = sections(cls.text)

    def assert_phrases(self, haystack, phrases):
        for phrase in phrases:
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, haystack)

    def test_replaces_the_old_skill(self):
        self.assertFalse((ROOT / "skills" / "claude-md-writer").exists())
        front = re.match(r"^---\n(.*?)\n---\n", self.text, re.S).group(1)
        self.assertRegex(front, r"(?m)^name: agents-md-writer$")
        description = re.search(r"(?m)^description: (.+)$", front).group(1)
        self.assert_phrases(description, ["AGENTS.md", "CLAUDE.md"])
        self.assertNotIn("Claude Code reads `CLAUDE.md`, not `AGENTS.md`", self.flat)

    def test_stays_under_the_agy_size_limit(self):
        self.assertLess(len(SKILL.read_bytes()), 24_000)

    def test_has_the_sections(self):
        for title in ("The layout", "Golden rules", "Claude Code visibility check",
                      "Workflow: new project", "Workflow: refactor", "Workflow: migrate from CLAUDE.md",
                      "Common mistakes", "Quality checklist", "Agent references", "Sources"):
            with self.subTest(title=title):
                self.assertIn(title, self.sections)

    def test_teaches_the_layout(self):
        self.assert_phrases(self.flat, [
            TABLE_RULE, "| Files or task | Rule |", ".agents/rules/", "200 lines", "24,000 bytes",
            "32 KiB", "500 lines", "no frontmatter", "`trigger:`", "git check-ignore",
            "ask a fresh session which instruction files it was given",
        ])

    def test_checks_claude_code_visibility(self):
        self.assert_phrases(flat(self.sections["Claude Code visibility check"]), [
            "CLAUDE.local.md", "above the repository", "~/.claude/CLAUDE.md", "2.1.277",
            "delete nothing and do not call the work done until the user chooses",
            "Add `@AGENTS.md` as the first line of the project's `CLAUDE.local.md`",
            "Keep or create a `CLAUDE.md` that contains only `@AGENTS.md`",
            "Continue, knowing that Claude Code will not see the project instructions",
        ])

    def test_migration_protects_the_content(self):
        self.assert_phrases(flat(self.sections["Workflow: migrate from CLAUDE.md"]), [
            "Show the plan and wait for the user's approval before changing anything",
            "If you cannot ask the user, delete nothing",
            "If `AGENTS.md` is a symlink to `CLAUDE.md`, make it a real file first",
            "points outside the repository",
            "Without git, keep the originals until the user agrees to delete them",
            "git rm",
        ])

    def test_verification_does_not_start_agents_unasked(self):
        self.assert_phrases(flat(self.sections["Quality checklist"]), [
            "ask a fresh session which instruction files it was given",
            "Don't start another agent session yourself without their consent",
            "does not make the work unfinished",
        ])

    def test_leaves_other_files_alone(self):
        self.assert_phrases(self.flat, [
            "Rule files that already have a `trigger:` frontmatter are agy rules: leave them unchanged",
            "If the user wants to keep `CLAUDE.md`, do not build a second layout",
            "GEMINI.md", ".cursor/rules/", ".github/copilot-instructions.md",
        ])

    def test_points_to_every_reference_and_source(self):
        self.assert_phrases(self.flat, [
            "references/claude-code.md", "references/antigravity.md", "references/codex.md",
            "references/grok.md", "context.fileName", "serejaris/personal-corp-os",
        ])


if __name__ == "__main__":
    unittest.main()
