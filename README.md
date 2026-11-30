# agents-md-writer

One skill, `agents-md-writer`, that writes and refactors project instructions for any coding
agent: a short `AGENTS.md` core, and rule files in `.agents/rules/` that agents read when a table
in the core sends them there.

```
AGENTS.md                      # core and rules table
.agents/rules/<topic>.md       # read when the table says so
```

It also moves existing `CLAUDE.md` and `.claude/rules/` instructions into this layout — it shows
a plan first and checks that Claude Code will still see them. Claude Code (2.1.277 and later;
2.1.281 on Bedrock or with telemetry off), Codex, Grok (in a trusted folder) and Antigravity (`agy`)
read `AGENTS.md`. Formerly the `claude-md` plugin.

## Install

- **Claude Code:** `/plugin marketplace add zinin/agent-plugins`, then
  `/plugin install agents-md-writer@zinin`.
- **Grok:** loaded from the Claude Code install; without Claude Code,
  `grok plugin marketplace add zinin/agent-plugins` and
  `grok plugin install agents-md-writer --trust`.
- **Antigravity (`agy`):** `agy plugin install https://github.com/zinin/agents-md-writer`.
- **Codex:** `codex plugin marketplace add zinin/agent-plugins`, then
  `codex plugin add agents-md-writer@zinin`.

## Use

Ask for what you need, for example "write AGENTS.md for this project" or "move our CLAUDE.md to
AGENTS.md". To call the skill by name: `/agents-md-writer:agents-md-writer` in Claude Code, Grok and
`agy`; `$agents-md-writer:agents-md-writer` in Codex.

## Moving from claude-md

The plugin was renamed: Claude Code reserves names that start with `claude-`.

- **Claude Code** (Grok follows): `claude plugin marketplace update zinin`,
  `claude plugin install agents-md-writer@zinin`, `claude plugin uninstall claude-md@zinin`.
- **Grok without Claude Code:** `grok plugin marketplace update`,
  `grok plugin install agents-md-writer --trust`, `grok plugin uninstall claude-md --confirm`.
- **Codex:** `codex plugin marketplace upgrade zinin`, `codex plugin add agents-md-writer@zinin`,
  `codex plugin remove claude-md@zinin`.
- **Your projects:** ask the skill to move their `CLAUDE.md` to `AGENTS.md`. After that,
  `project_doc_fallback_filenames = ["CLAUDE.md"]` in Codex's `config.toml` is no longer needed
  for them.

## Credits

`skills/agents-md-writer/` started from the `claude-md-writer` skill of
[serejaris/personal-corp-os](https://github.com/serejaris/personal-corp-os/tree/main/skills/claude-md-writer)
(MIT) and has since been rewritten around `AGENTS.md`.

## License

MIT — see [LICENSE](LICENSE).
