"""Per-agent references of the agents-md-writer skill."""
import unittest
from pathlib import Path

REFS = Path(__file__).resolve().parents[1] / "skills" / "agents-md-writer" / "references"
HEADINGS = ("What loads at start", "User level", "Limits", "Check what loaded",
            "Invoke this skill", "Notes")
FACTS = {
    "claude-code": ["2.1.277", "2.1.281", "CLAUDE.local.md", "claude-md-and-agents-md",
                    "~/.claude/CLAUDE.md", "/context", "/agents-md-writer:agents-md-writer",
                    "only when the user asks", "symlink", "`claude-md` (only `CLAUDE.md` files",
                    "does not read `AGENTS.md` at all",
                    "claude plugin disable cc-plugin-agents-md@builtin"],
    "antigravity": ["`trigger:`", "24,000 bytes", "20,000", "`trigger: glob`",
                    "~/.gemini/config/AGENTS.md", "/agents-md-writer:agents-md-writer"],
    "codex": ["AGENTS.override.md", "32 KiB", "project_doc_max_bytes",
              "project_doc_fallback_filenames", "~/.codex/AGENTS.md", "$agents-md-writer:agents-md-writer"],
    "grok": ["--trust", "grok inspect", "CLAUDE.md", "@AGENTS.md", ".claude/rules/", "~/.grok/rules/",
             "also checks `.claude/CLAUDE.md`", "`.gitignore` are skipped"],
}


def read(name):
    return (REFS / f"{name}.md").read_text(encoding="utf-8")


class ReferenceTest(unittest.TestCase):
    def test_every_reference_covers_the_same_headings(self):
        for name in FACTS:
            for heading in HEADINGS:
                with self.subTest(reference=name, heading=heading):
                    self.assertIn(f"\n## {heading}\n", read(name))

    def test_every_reference_states_its_facts(self):
        for name, facts in FACTS.items():
            text = " ".join(read(name).split())
            for fact in facts:
                with self.subTest(reference=name, fact=fact):
                    self.assertIn(fact, text)

    def test_exactly_these_references_and_no_stale_claim(self):
        self.assertEqual(sorted(p.stem for p in REFS.glob("*.md")), sorted(FACTS))
        for name in FACTS:
            self.assertNotIn("Claude Code reads `CLAUDE.md`, not `AGENTS.md`", " ".join(read(name).split()))


if __name__ == "__main__":
    unittest.main()
