# Grok

## What loads at start

In each folder from the repository root to the working directory, every one of `Agents.md`,
`Claude.md`, `CLAUDE.md`, `CLAUDE.local.md`, `AGENT.md` and `AGENTS.md` that exists, plus the rules
in `.grok/rules/`, `.claude/rules/` and `.cursor/rules/`. With Claude compatibility (on by
default) it also checks `.claude/CLAUDE.md` and `.claude/CLAUDE.local.md` at each level. Files
ignored by `.gitignore` are skipped. Instruction files in subfolders are picked up when Grok
reads there. `.agents/rules/` is not loaded.

Project instructions load only in a trusted folder: grant trust at the interactive prompt or pass
`--trust` (checked on 1.0.88).

## User level

`~/.grok/rules/`; with Claude compatibility, also `~/.claude/CLAUDE.md` and, under
`compat.claude.rules`, the rules in `~/.claude/rules/`.

## Limits

No size cap: each file loads in full, so the budgets in `SKILL.md` are the limit that matters.

## Check what loaded

`grok inspect` lists the instruction files it found and says whether the folder is trusted.

## Invoke this skill

From the slash menu; `/agents-md-writer:agents-md-writer` when the name is ambiguous.

## Notes

- A `CLAUDE.md` next to `AGENTS.md` is read too, so duplicated content loads twice. A one-line
  `@AGENTS.md` stub adds only that line: Grok does not expand the import (checked on 1.0.88).
