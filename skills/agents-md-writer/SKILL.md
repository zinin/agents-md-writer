---
name: agents-md-writer
description: Use when creating or refactoring AGENTS.md or CLAUDE.md files, or moving CLAUDE.md instructions to AGENTS.md - a short core, a rules table into .agents/rules/, size budgets and checks across coding agents
user_invocable: true
---

# AGENTS.md Writer

Writes and refactors a project's instructions so that any coding agent can use them: a short
`AGENTS.md` core, and rule files in `.agents/rules/` that agents read when the core sends them
there. Also moves existing `CLAUDE.md` instructions into this layout.

**Instructions are context, not configuration.** An agent reads them and tries to comply; nothing
enforces them. Anything that MUST happen every time belongs in a hook of the agent that runs it.

| Agent | Reads `AGENTS.md` |
|---|---|
| Claude Code | natively since 2.1.277, unless something hides it (see the visibility check) |
| Codex | yes |
| Grok | yes, in a trusted folder |
| Antigravity (`agy`) | yes |

## The layout

```
AGENTS.md                      # core and rules table: always in context
.agents/rules/<topic>.md       # read when the table says so
```

Skeleton of `AGENTS.md`:

```markdown
# Project Name

One-line description.

## Rules for specific files and tasks

Before reading or editing a file, or starting a task, that matches a row below, read the rule
file listed for it.

| Files or task | Rule |
|---|---|
| `src/api/**`, `tests/api/**` | `.agents/rules/api.md` |
| `migrations/**`, `**/*.sql` | `.agents/rules/database.md` |
| Deploying or releasing | `.agents/rules/deploy.md` |

## Commands

- `npm run dev` - development server
- `npm test` - tests

## Architecture

| Path | Purpose |
|---|---|
| `src/api/` | HTTP handlers |

## Key Patterns

**Pattern name**: one-line explanation.
```

Plain references, on purpose:

- Any agent that reads `AGENTS.md` can follow a path written in it; no agent-specific loader is
  needed.
- A rule file costs context only when it is read.
- `@path` imports load at launch in Claude Code and mean other things elsewhere. Don't use them.
- Nested `AGENTS.md` files are not loaded the same way everywhere (`agy` never loads those below
  the folder it starts in, Codex only those on the way to it). Put area rules in `.agents/rules/`
  with a row instead.

## Golden rules

| Rule | Why |
|---|---|
| `AGENTS.md` under 200 lines and 24,000 bytes; all `AGENTS.md` files on one path under 32 KiB together | it loads every session; `agy` cuts a rule file at 24,000 bytes, Codex stops at 32 KiB |
| Critical rules first | a long file gets half-followed |
| What every task needs stays in `AGENTS.md`, not behind the table | an agent may not open the rule file |
| The rules table sits near the top | agents act on it before they touch code |
| One topic per rule file, under 500 lines, plain Markdown with no frontmatter | a `trigger:` key makes `agy` load the file on its own (`trigger: always_on`: every session) |
| Every file in `.agents/rules/` has a row, and every row names a file that exists (`agy` `trigger:` rules excepted) | otherwise a rule is never read, or the agent hits a dead end |
| Link with a backticked path, never `@` | imports are not portable |
| `.agents/rules/` must not be ignored: check the planned paths with `git check-ignore` before writing | an ignored folder never reaches teammates; ask before changing `.gitignore` |
| Code style goes into linter and formatter configs | tools enforce it, instructions don't |
| Pointers over copies | files change, paths stay valid |

If the project uses the Claude Code symlink option — `.claude/rules` is a symlink to
`../.agents/rules` (see [references/claude-code.md](references/claude-code.md)) — that symlink and
the `paths:` frontmatter of the rule files are part of the layout: don't migrate, strip or delete
them.

Write the instructions in the language the project's existing instructions use.

## Claude Code visibility check

Run it in every workflow and in every agent — the project may be opened in Claude Code — before
deleting anything. Read [references/claude-code.md](references/claude-code.md) for it, whichever
agent you run in. Claude Code reads `AGENTS.md` only when nothing hides it. Blockers:

- a `CLAUDE.md` with its own content (more than the `@AGENTS.md` line) that stays in the project
  after the work — a source the migration moves and deletes does not count;
- a `.claude/CLAUDE.md` that stays, even one with only `@AGENTS.md`: an import resolves from the
  file that holds it, so that line points at `.claude/AGENTS.md`. Only a root `CLAUDE.md` with
  that single line is the stub;
- `CLAUDE.local.md` in the project root;
- `CLAUDE.md`, `.claude/CLAUDE.md` or `CLAUDE.local.md` in a folder above the repository
  (`~/.claude/CLAUDE.md` does not count);
- Claude Code older than 2.1.277 (2.1.281 on Bedrock or with telemetry off) — check
  `claude --version` when it is available;
- the user setting `claude-md`: Claude Code then reads only `CLAUDE.md` files (the reference says
  where the setting lives);
- the built-in AGENTS.md loader turned off: `claude plugin list` shows
  `cc-plugin-agents-md@builtin` as disabled, or a settings file has
  `"cc-plugin-agents-md@builtin": false` under `enabledPlugins` — in the project's
  `.claude/settings.json` it applies to everyone who works with the project.

The user setting `claude-md-and-agents-md` loads both files; with it the blockers in
`CLAUDE.local.md` and in folders above the repository don't apply, since they are this user's
own. A project `CLAUDE.md` with its own content still hides `AGENTS.md` from teammates. With
`managed-only` Claude Code reads no project instructions at all: tell the user.

A blocker that a way out below already settles — a `CLAUDE.local.md` that starts with
`@AGENTS.md`, or the root `CLAUDE.md` stub — needs no new choice.

With a blocker: explain it, then delete nothing and do not call the work done until the user
chooses — a bare approval of the plan chooses nothing, even when you recommended an option:

1. Add `@AGENTS.md` as the first line of the project's `CLAUDE.local.md` — only for that blocker;
   no `CLAUDE.md` appears in the repository. If that file is a link that leaves the repository,
   say so: the line would go into the link's target, for every project that uses it.
2. Keep or create a `CLAUDE.md` that contains only `@AGENTS.md` — fixes any blocker (move a
   `CLAUDE.md`'s own content into the layout first).
3. Turn the loader back on — only for that blocker: remove the `false` entry from the settings
   file that has it (in user settings, `claude plugin enable cc-plugin-agents-md@builtin` does it).
4. Continue, knowing that Claude Code will not see the project instructions.

In the report, unless the root `CLAUDE.md` stub stays, remind the user that teammates have the
same blockers when they keep their own `CLAUDE.local.md`, instruction files in a folder above
their clone, the `claude-md` setting or the loader turned off, or run Claude Code older than
2.1.277 (2.1.281 on Bedrock or with telemetry off); you cannot see their machines.

## Workflow: new project

1. If the project has Claude Code instructions of its own — `CLAUDE.md`, `.claude/CLAUDE.md`, a
   nested `CLAUDE.md` or `.claude/rules/`, other than the one-line `@AGENTS.md` stub and the Claude
   Code symlink option — use the migration workflow instead.
2. Read the code: how to build, test and run it, the main directories, the constraints that are
   easy to break. Write nothing an agent can read off the code itself.
3. Write `AGENTS.md` from the skeleton: critical constraints and commands in the core.
4. Move area and task rules into `.agents/rules/<topic>.md`, one row each.
5. Run the visibility check, then the quality checklist.

## Workflow: refactor

1. If the project has Claude Code instructions of its own — `CLAUDE.md`, `.claude/CLAUDE.md`, a
   nested `CLAUDE.md` or `.claude/rules/`, other than the one-line `@AGENTS.md` stub and the Claude
   Code symlink option — use the migration workflow instead.
2. Count the lines and bytes of `AGENTS.md`.
3. Run the visibility check. Before moving or deleting an existing file (a nested `AGENTS.md`, a
   rule file), show the plan with any blockers and their options, and get approval; delete it
   only as in the migration's step 5.
4. Move area and task content (SQL, deployment, one component's conventions) into
   `.agents/rules/<topic>.md` with a row; keep in `AGENTS.md` only what every task needs. Check
   that every removed paragraph landed somewhere.
5. Rule files that already have a `trigger:` frontmatter are agy rules: leave them unchanged,
   and add them to the table only if the user agrees.
6. Run the quality checklist.

## Workflow: migrate from CLAUDE.md

If the user wants to keep `CLAUDE.md`, do not build a second layout: check that file against the
general rules — size, critical rules first, no linter or formatter rules, pointers over copies —
and propose edits inside it. Otherwise:

1. **Inventory:** `CLAUDE.md`, `.claude/CLAUDE.md`, nested `CLAUDE.md` files,
   `.claude/rules/**/*.md` (with and without `paths:`), `CLAUDE.local.md`, existing `AGENTS.md`,
   `AGENTS.override.md` and `.agents/rules/`, every `@` import, and symlinks with their targets.
   Take the list from `git ls-files`, plus untracked or ignored files you find, marked as such; skip
   vendored folders (`node_modules/`, `vendor/`) and submodules. Run `git check-ignore` on the
   planned `.agents/rules/` paths and on `AGENTS.md` — it works before the files exist.
2. **Plan:** a table "from → to", name collisions, visibility blockers with their options, any
   `.gitignore` change the rules need, and what you will not move. Without git, or for an
   untracked or ignored source other than `CLAUDE.local.md`, ask here whether it may be deleted
   after the move, and for an ignored one also whether its content may go into tracked files:
   ignored files are often personal. If the user refuses either for a `CLAUDE.md` or
   `.claude/CLAUDE.md` with its own content, treat that as keeping `CLAUDE.md`: do not build the
   second layout; any other source the user does not release stays as it is, unmoved, and goes into
   the report. Show the plan and wait for the user's approval before changing anything. Approval of
   the plan is not a choice: each open question (a visibility option, an outside import, a
   `.gitignore` change, an ignored source going into tracked files) needs its own answer before you
   change anything; ask again if it is missing. If you cannot ask the user, delete nothing: report
   the plan and the pending choices, and stop.
3. **Move:**
   - If `AGENTS.md` is a symlink to `CLAUDE.md`, make it a real file first, before writing
     anything: the content lives in the target. Don't copy or write through links that leave
     the repository without consent.
   - `CLAUDE.local.md` is personal: don't move its content; only the visibility fix touches it.
   - what every task needs → the `AGENTS.md` core;
   - `.claude/rules/x.md` with `paths:` → `.agents/rules/x.md` without the frontmatter, plus a
     row with the same globs; keep subfolders;
   - rules without `paths:` (Claude Code loaded them every session) → the core, or, when clearly
     one topic, a rule file with a task row; the plan shows which;
   - nested `dir/CLAUDE.md` → `.agents/rules/dir.md` with a row `dir/**`;
   - `@` imports: instructions move in; reference documents stay where they are, linked with a
     condition ("when changing the architecture, read `docs/architecture.md`");
   - an import that points outside the repository (a shared file in the home folder, say):
     report it, and copy its content only if the user agrees;
   - an `AGENTS.md` that only says "read CLAUDE.md" is replaced; one with real content is merged
     — drop duplicates, tell the user about contradictions;
   - instructions that only make sense in Claude Code: keep them and flag them;
   - update paths in moved text (`.claude/rules/…`, "see CLAUDE.md"), and name other documents
     that still point at the old files.
4. **Coverage:** every heading, paragraph, bullet, table and code block of every source has a
   destination. Then run the quality checklist.
5. **Delete** only after the coverage check and the visibility choice, and only when
   `git check-ignore` reports nothing for the new files (`AGENTS.md` included) or the user chose
   to keep them local. Delete exactly the moved sources from the inventory — `CLAUDE.md`,
   `.claude/CLAUDE.md`, nested `CLAUDE.md` files and the moved files under `.claude/rules/`, not
   whole folders: tracked ones with `git rm`, an untracked or ignored one the user agreed to
   delete in step 2 with plain `rm`. Stage the new files with `git add` in the same step, unless
   they stay local, so the index holds the whole move and not only the deletions. Keep a
   `CLAUDE.md` that stays as the one-line `@AGENTS.md` stub. Without git, keep the originals
   until the user agrees to delete them. Leave the rest of `.claude/` alone. Remove a `CLAUDE.md`
   symlink to `AGENTS.md` at this step, not earlier; if the user chose the stub, replace the
   symlink with a real file that holds only `@AGENTS.md`.
6. **Report:** what moved where, what no longer applies (declined imports and links), what you
   flagged, the teammates' reminder, and other instruction files you found (`GEMINI.md`,
   `.cursor/rules/`, `.github/copilot-instructions.md`, an `AGENTS.override.md`, which hides
   `AGENTS.md` from Codex) — report them, don't change them.

A `CLAUDE.md` that contains only `@AGENTS.md`, with no blocker, is redundant here: propose
removing it in the plan, saying that teammates on Claude Code older than 2.1.277 still need it,
and keep it if the user declines.

## Common mistakes

| Mistake | Fix |
|---|---|
| `AGENTS.md` over 200 lines | move area and task rules into `.agents/rules/` |
| A rule file with no row in the table | add a row, or merge it into the core |
| `trigger:` frontmatter in a new rule file | remove it; only rules the user wrote for `agy` have it |
| `@docs/file.md` in `AGENTS.md` | write the path in backticks with a condition |
| Area rules only in a nested `AGENTS.md` | move them to `.agents/rules/` with a row, after the user approves |
| `CLAUDE.md` with its own content beside `AGENTS.md` | migrate it, or Claude Code skips `AGENTS.md` |
| "Run prettier" rules | tool config files |
| Full API docs or SQL inline | a rule file, or a link to the document |
| Only "don't" rules | give the alternative: "Don't X; use Y instead" |
| A rule that MUST hold every time | a hook |

## Quality checklist

- [ ] `AGENTS.md` under 200 lines and 24,000 bytes; critical rules first
- [ ] Rules table near the top; every row names a real file; every file in `.agents/rules/` has a
      row (existing `agy` `trigger:` rules excepted)
- [ ] Rule files: one topic each, under 500 lines, no frontmatter (existing `agy` `trigger:` rules
      excepted; `paths:` stays with the Claude Code symlink option)
- [ ] No `@` imports; no code style rules
- [ ] `git check-ignore` reports nothing for `AGENTS.md` and the rule files, unless the user chose
      to keep them local
- [ ] Claude Code visibility check done; blockers settled by the user's choice
- [ ] What loads: tell the user how to check it — ask a fresh session which instruction files it
      was given, or use `/context` in Claude Code, `grok inspect` in Grok. Don't start another
      agent session yourself without their consent; an unchecked load goes into the report and
      does not make the work unfinished.

## Agent references

Read the one for the agent you run in, and those for the agents the user names:

- [Claude Code](references/claude-code.md)
- [Antigravity (`agy`)](references/antigravity.md)
- [Codex](references/codex.md)
- [Grok](references/grok.md)

Any other agent that reads `AGENTS.md` follows the table too. Gemini CLI reads `GEMINI.md` by
default: add `"context": {"fileName": ["AGENTS.md", "GEMINI.md"]}` (the `context.fileName`
setting) to its `settings.json`.

## Sources

- code.claude.com/docs/en/memory — `AGENTS.md`, `CLAUDE.md`, imports, size
- antigravity.google/docs/rules — rule files, triggers, limits
- github.com/openai/codex, `docs/agents_md.md` — discovery, `project_doc_max_bytes`
- Grok user guide, project rules and folder trust (shipped in `~/.grok/docs/`)
- Gemini CLI docs, `context.fileName`

---

Started from [serejaris/personal-corp-os](https://github.com/serejaris/personal-corp-os/tree/main/skills/claude-md-writer)
`claude-md-writer` (MIT), rewritten around `AGENTS.md`. Checked with Claude Code 2.1.332,
agy 1.5.20, Grok 1.0.88 and Codex CLI 0.169.1 (Nov 2026).
