# Codex

## What loads at start

In each folder from the repository root down to the working directory, Codex takes the first of
`AGENTS.override.md`, `AGENTS.md` and the names in `project_doc_fallback_filenames`. Nothing
below the working directory loads. `.agents/rules/` is not loaded by itself; Codex follows the
table (checked on 0.169.1).

## User level

`~/.codex/AGENTS.md`.

## Limits

32 KiB for all project docs together (`project_doc_max_bytes`).

## Check what loaded

Ask a fresh session which instruction files it was given.

## Invoke this skill

`$agents-md-writer:agents-md-writer`

## Notes

- After a project is migrated, `project_doc_fallback_filenames = ["CLAUDE.md"]` in
  `~/.codex/config.toml` is no longer needed for it.
- An `AGENTS.override.md` hides the `AGENTS.md` beside it.
