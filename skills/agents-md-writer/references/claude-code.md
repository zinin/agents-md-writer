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
`claude-md-or-agents-md` (default), `claude-md-and-agents-md` or `managed-only`. It is read from
user or managed settings, not from the project. With `claude-md-and-agents-md` the file blockers
of the visibility check do not apply.

## User level

`~/.claude/CLAUDE.md`, applied to every project. It does not hide a project `AGENTS.md`.

## Limits

Aim for under 200 lines per instruction file; long files lose adherence.

## Check what loaded

`/context` shows what is in the context; `/memory` lists the instruction files.

## Invoke this skill

`/agents-md:agents-md-writer`

## Notes

- `CLAUDE.local.md` hides `AGENTS.md`; the line `@AGENTS.md` at its top brings it back (checked
  on 2.1.332).
- Mechanical loading by path, only when the user asks for it: make `.claude/rules` a symlink to
  `../.agents/rules` and give the rule files `paths:` frontmatter. Claude Code then loads a rule
  when it reads a matching file (checked; extra `trigger` or `globs` keys are harmless). Costs: a
  `.claude/` entry, globs written twice, symlinks are awkward on Windows, and Grok reads
  `.claude/rules/` too (whether it honours `paths:` is unverified).
