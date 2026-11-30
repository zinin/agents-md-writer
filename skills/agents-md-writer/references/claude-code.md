# Claude Code

## What loads at start

Since 2.1.277 Claude Code reads `AGENTS.md` natively (sessions on Bedrock or with telemetry off:
since 2.1.281). By default it reads it only when there is no `CLAUDE.md`, `.claude/CLAUDE.md` or
`CLAUDE.local.md` in the working directory or above; `~/.claude/CLAUDE.md` does not count. An
`AGENTS.md` in a subfolder loads when Claude reads a file there, if that folder has no
`CLAUDE.md`. `.agents/` is not read, so rule files load only through the table (checked on
2.1.332).

The setting "Project instructions" in `/config`
(`pluginConfigs["cc-plugin-agents-md@builtin"].options.instructionFiles`) takes
`claude-md-or-agents-md` (default), `claude-md-and-agents-md` (both files), `claude-md` (only
`CLAUDE.md` files: `AGENTS.md` is never read) or `managed-only` (no project instruction files);
the values are checked on 2.1.332. It is read from user or managed settings
(`~/.claude/settings.json` or the managed settings file), not from the project. With
`claude-md-and-agents-md` the blockers in `CLAUDE.local.md` and in folders above the repository
do not apply; `claude-md` is a blocker of its own.

## User level

`~/.claude/CLAUDE.md` and the rules in `~/.claude/rules/`, applied to every project.
`~/.claude/CLAUDE.md` does not hide a project `AGENTS.md`.

## Limits

Aim for under 200 lines per instruction file; long files lose adherence.

## Check what loaded

`/context` shows what is in the context; `/memory` lists the instruction files.

## Invoke this skill

`/agents-md-writer:agents-md-writer`

## Notes

- `CLAUDE.local.md` hides `AGENTS.md`; the line `@AGENTS.md` at its top brings it back (checked
  on 2.1.332).
- A root `CLAUDE.md` that contains only `@AGENTS.md` brings it back past any blocker of the
  visibility check. Without one of these two fixes, or turning a disabled loader back on, Claude
  Code does not see the project instructions; the user chooses (the visibility check in
  `SKILL.md`).
- The loader is the built-in plugin `cc-plugin-agents-md` (`claude plugin list` shows it). With it
  turned off — `claude plugin disable cc-plugin-agents-md@builtin`, or
  `"cc-plugin-agents-md@builtin": false` under `enabledPlugins` in user, project or local settings
  — Claude Code does not read `AGENTS.md` at all; a `CLAUDE.md` or `CLAUDE.local.md` that imports
  it still works (checked on 2.1.332).
- Mechanical loading by path, only when the user asks for it: make `.claude/rules` a symlink to
  `../.agents/rules` and give the rule files `paths:` frontmatter. Claude Code then loads a rule
  when it reads a matching file (checked; extra `trigger` or `globs` keys are harmless). Costs: a
  `.claude/` entry, globs written twice, symlinks are awkward on Windows, and Grok reads
  `.claude/rules/` too (whether it honours `paths:` is unverified).
