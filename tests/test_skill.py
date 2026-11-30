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

    def test_a_disabled_claude_loader_is_a_blocker(self):
        self.assert_phrases(flat(self.sections["Claude Code visibility check"]), [
            "the built-in AGENTS.md loader turned off",
            "`claude plugin list` shows `cc-plugin-agents-md@builtin` as disabled",
            "`\"cc-plugin-agents-md@builtin\": false` under `enabledPlugins`",
            "applies to everyone who works with the project",
            "Turn the loader back on — only for that blocker",
            "or the loader turned off",
        ])

    def test_symlink_option_is_recognised_from_the_project(self):
        self.assert_phrases(flat(self.sections["Golden rules"]), [
            "If the project uses the Claude Code symlink option — `.claude/rules` is a symlink to "
            "`../.agents/rules`",
        ])
        self.assertNotIn("If the user asked for the Claude Code symlink option", self.flat)

    def test_checklist_spares_agy_rules(self):
        self.assertIn("existing `agy` `trigger:` rules excepted",
                      flat(self.sections["Quality checklist"]))

    def test_project_claude_md_with_content_is_a_blocker(self):
        self.assert_phrases(flat(self.sections["Claude Code visibility check"]), [
            "a `CLAUDE.md` with its own content (more than the `@AGENTS.md` line) that stays in "
            "the project after the work",
            "a source the migration moves and deletes does not count",
            "that line points at `.claude/AGENTS.md`",
            "Only a root `CLAUDE.md` with that single line is the stub",
            "the user setting `claude-md`",
            "2.1.281", "whichever agent you run in",
        ])

    def test_other_workflows_redirect_to_migration_but_not_for_the_stub(self):
        for title in ("Workflow: new project", "Workflow: refactor"):
            self.assert_phrases(flat(self.sections[title]), [
                "`CLAUDE.md`, `.claude/CLAUDE.md`, a nested `CLAUDE.md` or `.claude/rules/`",
                "other than the one-line `@AGENTS.md` stub",
            ])

    def test_refactor_asks_before_moving_files(self):
        self.assert_phrases(flat(self.sections["Workflow: refactor"]),
                            ["Before moving or deleting an existing file", "get approval"])

    def test_migration_gates_deletion(self):
        self.assert_phrases(flat(self.sections["Workflow: migrate from CLAUDE.md"]), [
            "planned `.agents/rules/` paths",
            "only when `git check-ignore` reports nothing for the new files (`AGENTS.md` included) "
            "or the user chose to keep them local",
            "not whole folders", "with plain `rm`",
            "Stage the new files with `git add` in the same step",
            "treat that as keeping `CLAUDE.md`: do not build the second layout",
            "whether its content may go into tracked files",
            "any other source the user does not release stays as it is, unmoved",
            "git ls-files", "`node_modules/`", "submodules", "untracked or ignored",
        ])

    def test_migration_protects_private_and_outside_content(self):
        migration = flat(self.sections["Workflow: migrate from CLAUDE.md"])
        self.assert_phrases(migration, [
            "`CLAUDE.local.md` is personal: don't move its content",
            "update paths in moved text", "what no longer applies",
            "teammates on Claude Code older than 2.1.277",
        ])
        self.assertLess(migration.index("make it a real file first"),
                        migration.index("→ the `AGENTS.md` core"))

    def test_migration_keeps_existing_protections(self):
        self.assert_phrases(flat(self.sections["Workflow: migrate from CLAUDE.md"]), [
            "Leave the rest of `.claude/` alone", "teammates' reminder", "what you will not move",
        ])

    def test_wording_of_triggers_and_description(self):
        front = re.match(r"^---\n(.*?)\n---\n", self.text, re.S).group(1)
        self.assertIn("AGENTS.md or CLAUDE.md", front)
        self.assertIn("`trigger: always_on`", flat(self.sections["Golden rules"]))

    def test_a_bare_approval_chooses_nothing(self):
        self.assert_phrases(flat(self.sections["Claude Code visibility check"]),
                            ["a bare approval of the plan chooses nothing"])
        self.assert_phrases(flat(self.sections["Workflow: migrate from CLAUDE.md"]), [
            "Approval of the plan is not a choice",
            "a visibility option, an outside import, a `.gitignore` change",
            "needs its own answer before you change anything",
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
