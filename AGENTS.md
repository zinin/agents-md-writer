# agents-md-writer (plugin source)

This file is for work inside this repository. It is not a plugin component.

- Load the working tree in Claude Code with `claude --plugin-dir "$PWD"` (disable a marketplace
  copy first, re-enable it afterwards); in Grok with `grok plugin install "$PWD" --trust` — a
  snapshot copy: after a change, `grok plugin uninstall agents-md-writer --confirm`, install
  again and start a new session. Keep one snapshot at a time.
- Antigravity (`agy`): `agy plugin validate .` (expected: no errors, one warning that the root
  `AGENTS.md` is never loaded; `--strict` fails on it). Try a snapshot with
  `agy plugin install "$PWD"`; `agy plugin uninstall agents-md-writer` before installing again.
- Tests: `python3 -m unittest discover -s tests`.
- The skill started as a vendored copy of `claude-md-writer` (MIT): when editing it, keep the
  attribution in README.md (Credits) and at the end of `SKILL.md`.
- Do not bump `.claude-plugin/plugin.json` or `.antigravity-plugin/plugin.json` on a feature
  branch; a release is a separate `chore(release): X.Y.Z` commit on master that bumps both, with
  an annotated tag `agents-md-writer--vX.Y.Z`.
- Before a PR: `git rm -r docs/superpowers/` when it exists, and commit.
