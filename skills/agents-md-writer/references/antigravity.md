# Antigravity (`agy`)

## What loads at start

`AGENTS.md` / `GEMINI.md` and `.agents/AGENTS.md` from the folder `agy` starts in and its parents
up to the repository root. It never loads instruction files from folders below that one, even
when it reads files there.

`.agents/rules/*.md` load by themselves only with a `trigger:` frontmatter. This layout leaves
rule files without one, so they load only through the table. For such a file `agy` writes
`Invalid rule trigger` to its log; the file is simply not loaded (checked in `agy -p` 1.5.20, not
in the interactive UI).

`trigger: glob` did not fire in `agy -p` 1.5.20, neither on reading nor on editing a matching
file — don't rely on it.

## User level

`~/.gemini/config/AGENTS.md` (also `~/.gemini/AGENTS.md`, and the `GEMINI.md` names).

## Limits

24,000 bytes per rule file; the rest is cut off. Always-on rules share a budget of 20,000 tokens;
past it, rules turn into pointers to their files.

## Check what loaded

Ask a fresh session which instruction files it was given.

## Invoke this skill

`/agents-md-writer:agents-md-writer`. Without the plugin prefix the command is not found (checked on
1.5.20).

## Notes

- `CLAUDE.md` is not documented as read.
- The include syntax is `@[label](path)`; this layout does not use it.
