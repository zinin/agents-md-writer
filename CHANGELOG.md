# Changelog

All notable changes to agents-md-writer will be documented here.

## [0.18.0] - 2026-11-30

### Changed
- **Renamed `claude-md` to `agents-md-writer`**, and its skill `claude-md-writer` to the same
  name. Claude Code reserves names that start with `claude-`. Reinstall under the new name
  (README, "Moving from claude-md").
- **The skill writes `AGENTS.md`**: a short core with a table that points into `.agents/rules/`,
  instead of `CLAUDE.md` and `.claude/rules/`.

### Added
- Antigravity (`agy`) manifest.
- Migration from `CLAUDE.md` with a check that Claude Code will still see the instructions.
- Per-agent references for Claude Code, Antigravity, Codex and Grok.

### Removed
- Guidance for writing `CLAUDE.md` itself: the `.claude/rules/` with `paths:` layout (an opt-in
  note for Claude Code remains), auto memory, `claudeMdExcludes`, glob budgets and `/doctor`.
- The Codex section about `project_doc_fallback_filenames`: Codex reads `AGENTS.md` natively.

## [0.17.0] - 2026-09-28

### Added
- **Codex section in `claude-md-writer`.** How Codex reads `CLAUDE.md` through
  `project_doc_fallback_filenames`, why `AGENTS.md` in the same folder hides it, and that
  `.claude/rules/` are read by hand. Invoked in Codex as `$claude-md:claude-md-writer`.

## [0.16.0] - 2026-09-27

### Changed
- **Split out of claude-mesh 0.15.0.** The `claude-md-writer` skill moved here with its history.
  The skill keeps its name and is invoked as `/claude-md:claude-md-writer`.
