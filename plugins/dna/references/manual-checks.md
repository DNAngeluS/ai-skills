<!-- when: a dna skill tells you to run validate_layer.py or check_repo.py and python3 is missing, blocked, or not allowed in this environment -->
# Manual checks (when the scripts cannot run)

The scripts are a convenience. When they cannot run, do the checks below by hand with ordinary shell commands and report the result in the same words the script would use (`FAIL <path>: <reason>`, `WARN ...`, then `OK` or `FAIL`). Say in your report that the check was manual. Never skip the check silently.

## In place of `validate_layer.py <node>`

Run only the parts that concern the files you touched, plus the first three always.

| Check | How | Fail when |
|---|---|---|
| Required files | `ls <node>/AGENTS.md <node>/.agents/status.md` | either is missing |
| Tier-0 budgets | `wc -c AGENTS.md CLAUDE.md .agents/status.md .memory/INDEX.md` | over 8192 / 1536 / 4096 / 6144 bytes |
| Session-start set | add the bytes of `AGENTS.md`, `.memory/INDEX.md`, `.agents/status.md` | total over 12288 |
| File budgets | `wc -c` on each file you wrote | epic over 6144; task or directional handoff over 4096; living handoff over 3072; plan or workflow over 8192; card or decision over 3072; project card over 2048 |
| `when:` header | `head -1 <file>` for each `.md` under `.agents/` and `.memory/` | first line is not `<!-- when: ... -->` |
| Names | `ls .agents/epics .agents/tasks .memory/decisions` | not `EPIC-<slug>.md`, `TASK-<epic>-<nn>.md`, `DEC-<nn>-<slug>.md` |
| Status values | `grep -n '\*\*Status:\*\*' .agents/epics/* .agents/tasks/*` | first word is not `todo`, `in-progress`, `blocked` or `done` (older words such as drafted or planned are a WARN) |
| Index | for each `.md` under `.memory/`, `grep -c <name> .memory/INDEX.md` | a file is not listed, or `.memory/` exists without `INDEX.md` |

Skip everything under `runs/`, `archive/`, `scripts/`, `skills/`, `templates/`, `tools/`. Warn (do not fail) on: a `to-`/`from-` handoff dated more than 14 days ago; `AGENTS.md` over 6144 bytes in a node with no epics, tasks, handoffs or `.memory/`; two or more child folders with their own `AGENTS.md` and no `.memory/projects/`; a task id that appears in two rows of an epic table; a task card whose status differs from its epic row (the table wins).

Stage, if you must state it: two or more children with `AGENTS.md` → domain; else `.memory/` exists → mature; else any of `.agents/epics`, `tasks`, `handoffs` exists → standard; else tiny.

## In place of the hooks

Without Python the session-start preload and the pre-compact reminder do not run. At session start read `.agents/status.md` yourself (the `status` skill does this). Before clearing or compacting, compare the date in `status.md` with `git log -1 --format=%ad --date=short` and `git status --short`; if work is newer, run `save-state`.

## In place of `check_repo.py` (this marketplace repo only)

| Check | How | Fail when |
|---|---|---|
| Frontmatter | `head -5 plugins/*/skills/*/SKILL.md` | no `name:` or `description:`; `name` differs from the directory; a `description` that contains `: ` or ` #` is not wrapped in quotes |
| Lengths | count characters of each `name` and `description` | name over 64, description over 1024 |
| Versions | `grep -n '"version"' plugins/*/.claude-plugin/plugin.json plugins/*/.gemini-plugin/plugin.json .claude-plugin/marketplace.json` | the numbers for one plugin differ |
| Links | for each relative Markdown link in `plugins/`, `ls` the target | the target does not exist |
| Index | `ls plugins/*/skills/` against the table in `CONTEXT.md` | a skill directory has no row, or a row has no directory |
| Changelog | `git status --short` | files changed and `CHANGELOG.md` is not among them |
