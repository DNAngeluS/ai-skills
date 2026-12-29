# Changelog

Timeline of what changed in this repo. Newest first. Every change lands here in the same
commit that makes it — see the changelog rule in [AGENTS.md](AGENTS.md#changing-this-repo).

Format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Dates are `YYYY-MM-DD`.
Entries record **what changed**; the reasoning behind a decision goes in
[CONTEXT.md](CONTEXT.md#decisions), linked from the entry when it matters.

## [Unreleased]

### Fixed

- 2026-12-29 — `.agents/status.md` shipped stale in the 0.2.1 commit (it still said the work was uncommitted and asked whether to commit `.gemini-plugin/`); corrected. No plugin file changed, so no version bump.

## [0.2.1] — 2026-12-29

### Added

- 2026-12-29 — `plugins/dna/.gemini-plugin/plugin.json` is now in git (added with `git add -f`; this checkout's `.git/info/exclude` still lists the folder). Checked on Antigravity CLI 1.6.4: `agy plugin validate` reads it and reports 10 skills; the CLI looks for `plugin.json` at the plugin root, in `.antigravity-plugin/` or in `.gemini-plugin/`, and `.gemini-plugin/` takes precedence when a root file also exists; with only the Claude manifest present, validation fails. Not known: which of the three locations Antigravity will keep long term.
- 2026-12-28 — `plugins/dna/gemini-extension.json`: the manifest Gemini CLI reads. `gemini extensions validate plugins/dna` passes, and after `gemini extensions link` all ten skills are listed as enabled. Installs from a clone (`link` or `install ./plugins/dna`), not from the GitHub URL, because Gemini wants the manifest at a repository root. Why it is not at the root: [CONTEXT.md](CONTEXT.md#decisions).
- 2026-12-28 — Antigravity CLI column in `plugins/dna/references/capabilities.md`; install commands for Gemini CLI, Antigravity and Codex in `README.md`.

### Changed

- 2026-12-28 — `plugins/dna/hooks/hooks.json` now serves Claude Code and Gemini CLI from one file: the command resolves the plugin root from `CLAUDE_PLUGIN_ROOT` or Gemini's `${extensionPath}`, the `SessionStart` matcher is gone (Gemini matches lifecycle events by exact string, so the regex never fired there; Claude Code only has those four sources), and `PreCompress` is added beside `PreCompact`. `claude plugin validate` reports `PreCompress` as an unknown event that it ignores; that warning is expected.
- 2026-12-28 — `layer_hook.py session-start` prints JSON (`hookSpecificOutput.additionalContext`) instead of plain text, the form both CLIs accept. Checked live on Claude Code: a headless session answered from the preloaded status with no tool call.
- 2026-12-28 — `dna` 0.2.0 -> 0.2.1 in all three manifests and the marketplace entry.
- 2026-12-28 — Correction to the 0.2.0 notes: `.gemini-plugin/plugin.json` is the manifest Antigravity reads, not a dead file.

### Tested

- 2026-12-28 — Antigravity CLI 1.6.4 (`agy`), which already had `dna` installed from this checkout. Trigger check, headless: a crew prompt loaded `crew`, a status prompt loaded `status` (and ran the validator), a near-miss loaded nothing. Full crew run on a scratch copy, auto mode, 7 minutes, 132k tokens: two workers (cheap and mid tier, both briefs carrying the ten-line block) and a top-tier oracle defined read-only; the oracle question and answer were saved under `.agents/runs/`; the orchestrator re-measured sizes and links (they match `wc -c`) and caught a quote the cheap worker had invented plus eight false broken links. A first attempt in `accept-edits` mode ended after 36 seconds when a shell command was denied. Folded in: agent scratch folders under `.agents/runs/` are the exception to the orchestrator's ownership of the layer; the closing check is for work that changed files; read-only for an oracle is checked afterwards where the runtime cannot enforce it; Antigravity's subagent and messaging tools in the capability map. Reported by the run and not acted on: Antigravity listed `crew` by name only, because the skill descriptions did not fit its context budget.

### Not done

- Gemini CLI could not run a model on the owner's account ("client is no longer supported", migrate to Antigravity), so on Gemini only validation and skill discovery were checked; its hooks have never fired.
- Antigravity loads no dna hooks: it reads a root `hooks.json` in the Agent Plugins format, which was not verified, so none was written.

## [0.2.0] — 2026-12-28

### Fixed

- 2026-12-28 — Layer contract brought in line with the tested skills: the `agentize` write rule describes archive-verbatim instead of `git mv` plus an undo script; the never-implemented "routes point at archive or runs" warning is removed; `.agents/exports/` is in the file set; `.agents/plans/` is defined; the intro names every skill that touches the layer. Why: [CONTEXT.md](CONTEXT.md#decisions).
- 2026-12-28 — Validator: the 6 KB `AGENTS.md` warning now applies to tiny nodes only (it fired on standard nodes, which are allowed 8 KB).
- 2026-12-28 — Stale repo docs: `.agents/status.md` rewritten for the current state; `CONTEXT.md` skill path, plugin list, a late-recorded decision for `nacel`, and the "Candidates to migrate" section (both candidates are gone from user scope); `AGENTS.md` and `README.md` no longer describe installing a single skill by symlink; this changelog now has dated sections for 0.1.0, 0.1.1 and 0.1.2, cut at the existing version-bump entries (no entry text changed).
- 2026-12-28 — Small skill fixes: `plan` no longer marks a dropped task `blocked`; `domain-init` no longer says "in this repo"; `save-state` names the directional handoff as the one write outside its node; `handoff` states when a file is `to-` and when `from-`; `status` reuses text a session-start hook already printed.

- 2026-12-28 — Quoted the `description:` frontmatter in eight `dna` skills (agentize, crew, domain-init, export-context, handoff, plan, review-board, ship). The unquoted text contained `: `, which strict YAML parsers reject ("mapping values are not allowed here"); Claude Code loaded it anyway, other providers may not. Text is unchanged, only single-quoted. `save-state` and `status` already parsed and were left as they were. All ten now pass `yaml.safe_load`; `claude plugin validate` passes. No version bump yet.

- 2026-12-20 — Changed the NACel repository URL from SSH to HTTPS because ChatGPT rejected the SSH form during marketplace import. The private repository and `plugin` subdirectory are unchanged. A successful cloud sync and a fresh local install still need verification.

### Changed

- 2026-12-28 — `dna:crew` independent runs, findings folded in, status `tested`. Trigger check with `claude -p --plugin-dir`: 5 of 5 natural phrasings (English and Spanish, including "ask the oracle") loaded `dna:crew`; "review this plan" loaded `review-board`; two near-misses loaded nothing. Run 1, Claude Code headless on a scratch copy: one cheap worker (inventory), one mid worker (deletion candidates with dependents), a fresh top-tier agent as oracle; both worker briefs carried the ten-line block, private scratch folders and a "not checked" part; the oracle returned CHANGES with one blocking point that the orchestrator checked and applied; byte counts matched `wc -c` on all ten skills; about 4.5 minutes, 5.64 USD. Run 2, Codex CLI 0.179 given only the SKILL.md path: followed the mode, degraded correctly when its sandbox mounted `.agents/` read-only and delivered the report inline; same byte counts; 41k tokens. Folded in: a refused permission, denied tool or read-only mount is a limit to step down from, never to work around; "row" is defined; one-script work is not delegated; small tasks skip the mode but bulk reading still earns a worker; orders between sessions live in files while a worker brief may live in its message; a second-family oracle is an outward action; what to send when the artefact is your own proposal; wait for the oracle only when its verdict is the only next step; save a hard-to-undo verdict under `.agents/runs/`; tiers for in-process subagents. Not tested: seats and spawned leads (neither task needed one), an oracle that is another session, the handoff-file fallback, Gemini, Grok and opencode. `review-board` stays `draft`.
- 2026-12-28 — `.gitignore` excludes `.agents/runs/` (run evidence).

- 2026-12-28 — `dna:crew` rewritten as a provider-neutral divide-and-conquer mode (status back to `draft`: no independent run yet). Roles by ownership: orchestrator, optional seat or spawned lead (a lead must own verification; one that only relays is forbidden), one-row workers, read-only oracle. The `advisor` tool, model names and the opening tool ritual are gone; tiers are cheap / mid / top. New rules from real use: verify numbers and safety claims first, write scopes and private scratch folders, one row per worker, nobody waits for the orchestrator on ordinary work, idle check, burst budget, a blocking variant where the runtime sends no completion notice. New references: `crew/references/brief.md` (ten-line block pasted into every brief, brief fields, five-part report with a mandatory "not checked", lead brief, closing check) and `crew/references/oracle.md` (who can be the oracle, when to ask, question and answer formats, handoff-file fallback, how to answer when this session is the oracle). Why: [CONTEXT.md](CONTEXT.md#decisions).
- 2026-12-28 — `dna:review-board` uses the oracle instead of the advisor, names tiers instead of the Agent tool, and asks reviewers for a "not checked" line. Status back to `draft`.
- 2026-12-28 — Every skill that runs `validate_layer.py` (status, save-state, agentize, adopt mode, domain-init, plan) now points to the manual checks when Python cannot run, instead of "skip if unreachable".
- 2026-12-28 — `dna` 0.1.2 -> 0.2.0 in `plugin.json`, `.gemini-plugin/plugin.json` and `marketplace.json`; the Gemini manifest and the marketplace entry now describe all ten skills.
- 2026-12-28 — `AGENTS.md` asks for `scripts/check_repo.py` (or its manual equivalent) before finishing; `CONTEXT.md` records the three decisions behind this change.

- `plugins/dna/.claude-plugin/plugin.json` description now lists all ten skills instead of the original four (domain init, agentize, save state, handoff). Description only; version stays 0.1.2.

### Added

- 2026-12-28 — Contract rules from long real use: an id is never reused, the epic table outranks a task card, a child's `status.md` outranks the domain's row, a generated file has one source, and how a crew seat maps onto node files. Validator warns on a task id in two table rows and on a card whose status differs from its epic row (one such warning on the Crytek domain, read-only run). Not done: `save-state` step 7 still carries its four case rules inline; hook staleness still ignores committed work; third-party `mattpocock-skills` is still unpinned.

- 2026-12-28 — `plugins/dna/references/capabilities.md`: capability map per agent CLI (Claude Code, Codex, Gemini CLI, Grok Build, opencode), checked against each `--help` on this date, with "not checked" cells and what to do when a capability is missing.
- 2026-12-28 — `plugins/dna/references/manual-checks.md`: shell-only equivalents of `validate_layer.py`, the hooks and `check_repo.py`, for environments where Python is missing or not allowed.
- 2026-12-28 — `scripts/check_repo.py` (stdlib, read-only): frontmatter that a strict YAML parser would reject, name and length limits, equal versions across manifests, relative links under `plugins/`, the `CONTEXT.md` skill index, and a warning when changes lack a changelog entry. Run against the tree before the frontmatter fix, it reports the eight broken skills. Not done: Gemini still needs a real `gemini-extension.json` (`.gemini-plugin/` is not read by Gemini CLI 0.49); hooks are still Claude-specific; no trigger evals; the crew redesign has had no independent run on any CLI.

- Marketplace entry `nacel`: the Nocturne Aegis Cel illustration pipeline, listed by reference (`git-subdir` source, path `plugin`, SSH URL) from the private repository `AbyssalHelix/nacel`; nothing is vendored here. Only people with access to that repository can install it. Not yet done: a clean install from a second machine.

## [0.1.2] — 2026-11-02

### Changed

- `dna` plugin version 0.1.1 -> 0.1.2 (save-state gaps), in both `plugin.json` and `marketplace.json`.

- `save-state` step 7 gains four rules found when the Crytek domain status (25 KB) was trimmed in real use: oversized status goes verbatim to `.agents/archive/status-before-trim-<date>.md` with a "may be stale" `when:` header and the trim is reported for review; epic tables past about 25 rows archive older `done` rows; legacy status words are never dropped in a status-only pass; and when the router or INDEX alone overflows the 12 KB session-start set, report byte counts and candidates instead of cutting them.

## [0.1.1] — 2026-11-02

### Changed

- `dna` plugin version 0.1.0 -> 0.1.1 (adopt mode, validator status fix), in both `plugin.json` and `marketplace.json`.

- Adopt mode for `agentize` and `domain-init` (`agentize/references/adopt.md`): a node that already has `.agents/status.md` gets the `dna:layer` marker, a missing `.memory/INDEX.md` (generator-owned shards listed, never edited) and a CLAUDE.md pointer; no content is rewritten and oversized status is left to `save-state`. Previously both skills stopped at step 1. Found by running domain-init on Crytek (25 KB status). Independent adopt runs on scratch copies of FirstPersonShooter and the Crytek domain level (originals read-only): only the marker line and the index/pointer files differed, the index named the real generator (`crytek_index.py`), and findings were folded in (every `.md` file needs its own index row, never replace an existing INDEX, partial generator ownership, case-collision with `index.json`, pointer test, no-child-table and symlink/worktree reporting, session-start budget effect).
- Validator status check reads only the `**Status:**` value, ignores prose, treats known legacy words (drafted, planned, open, fixed, superseded, ...) as WARN instead of FAIL, and accepts a trailing date. Crytek FAILs 57 -> 41 with 9 WARNs, all remaining FAILs genuine size or header problems.

## [0.1.0] — 2026-11-02

### Added

- `dna` plugin version 0.0.1 -> 0.1.0: ten skills (status, save-state, handoff, agentize, domain-init, crew, ship, plan, export-context, review-board) plus opt-in hooks. Installed plugins only update when this number changes, so bump it on each release. Bumped in both `plugin.json` and the `marketplace.json` entry; keep them equal.

- `AGENTS.md` carries the `<!-- dna:layer v1 -->` marker so the hooks act in this repo; `CLAUDE.md` trimmed under the tiny budget and its stale install instructions (old top-level `skills/` symlinks) replaced with `--plugin-dir` / marketplace install.

- `.agents/status.md` for this repo, written by `/dna:save-state` as the first real use of `status` and `save-state` (both run from a stale `dna@synced` copy with only those two skills; `dna@dnangelus` was installed afterwards). Goal, open questions and last-session summary; no epic.

- Skills `dna:plan` (draft-first POC plans: epic file + task table + cards only for delegated work, `references/epic-template.md`), `dna:export-context` (portable briefing for an external chat; secrets stripped always, sensitive nodes get an outline approval first; print, save only on request to `.agents/exports/`), `dna:review-board` (advisor plus 2-3 fresh-context cheap reviewers with distinct lenses, merged into one ranked verdict; builds on crew). Independent run of plan: epic with 6 tasks and 5 cards, validator OK, single-step request correctly stayed in status; findings folded in for plan (check existing work first, assumptions that change the task list count as blocking, Open questions section, Wave and Card columns, card fields aligned with the layer contract, status-update and extend-vs-create rules, English prose in non-English nodes). Independent run of export-context on two sensitive scratch copies (personal tax data; Crytek project): both treated as sensitive, outline step applied, leak scans clean; findings folded in (when-in-doubt tie-break, outline format and approval scope, no reading upward in sensitive trees, individuals' identifiers left out, stale-marking convention, cut order, save-path and gitignore advice). Independent run of review-board, which reviewed the `ship` skill with three cheap reviewers plus the advisor (about 10 tool calls, nothing edited). The board's own ship findings were applied: a PR word no longer implies a push, tags and releases need their own word, merge forbids `--auto`/`--admin` and names `--delete-branch` only on request, failing or pending checks stop the merge, merge state comes from `gh pr view`, cleanup requires a clean tree and no unpushed commits before any `-D`, shorter description. review-board itself: skip only when short and low-stakes (explicit request overrides), two reviewers for a targeted question, fewer findings preferred, grounded severity beats majority, merged list written before calling the advisor, read-only verified after.

- Skill `dna:ship`: commit (stage by name, detailed message, repo-required changelog), then push / PR / merge / post-merge cleanup each only on the user's explicit word. Direct commit on the default branch only where the repo's `AGENTS.md` says so; local cleanup uses `branch -d`, remote deletion only if asked. Trigger check: 3 of 3 commit/cleanup phrasings and 2 of 5 PR phrasings triggered ("create the PR" and "push this branch and open a PR" did; "open a pull request from this branch" did not, intermittent); description widened once. One independent run on a scratch repo with a bare remote (commit-only, branch-on-main rule, push, `--no-ff` cleanup, failing hook) found no safety slips; findings folded in: changelog drafted into the same commit, branch carries uncommitted edits, non-fast-forward push stops and asks, hook-failure handling, test-command discovery, fetch before cleanup and squash-merge `-d` refusal, attribution only when prescribed.

- Skill-index status values redefined as draft / tested / stable / archived; the six `dna` skills with an independent run are marked `tested`.

- Skill `dna:crew`: operator/advisor/workers operating mode (roles table, verification and single-writer rules, advisor points, worker brief shape, cost guidance without hard caps). Invocation counts as the user's opt-in to subagents; it does not widen commit/push permission. Writes nothing. Trigger check 3/3. One independent run (a small read-only lookup) found the mode too heavy for it; folded in: a "when not to use" section with a 5-call/200-line test, a two-line invocation answer, advisor skipped for small tasks, and which rules apply to read-only work. The advisor-fallback path is untested.

- Trigger check for `dna:agentize` and `dna:domain-init` with `claude -p --plugin-dir`: 4/4 natural prompts triggered the right skill; 2 near-miss prompts (add a README, explain the repo) triggered none.

- README rewritten for the marketplace layout (`plugins/dna/`, install commands, the dna layer, hooks opt-in); the old top-level `skills/` text is gone.

- Hooks `plugins/dna/hooks/` (`hooks.json` + stdlib `layer_hook.py`), opt-in: they act only where the nearest `AGENTS.md` carries `<!-- dna:layer v1 -->` (first 2 KB) and `.agents/status.md` exists; an unmarked nearer `AGENTS.md` means silence, so no tokens are spent in non-dna projects. SessionStart preloads `.memory/INDEX.md` head and `status.md`, capped at 8 KB. PreCompact shows a `systemMessage` reminder to run `/dna:save-state` when non-layer work is newer than `status.md`. No Stop hook (fires every turn). Never writes or blocks, always exits 0. `agentize` and `domain-init` now write the marker; the layer contract documents it. Verified by piping hook JSON, `claude plugin validate`, and a live `claude -p --plugin-dir` run where the model answered from the preloaded status. Existing layers (Crytek, AI, etc.) need the marker line added to opt in.

- Skill `dna:domain-init`: domain layer for a folder of projects (router `AGENTS.md`, status table with one row per child, `.memory/INDEX.md` and one card per child). Reads children, never writes into them; reuses agentize's no-loss rules. One independent run on a scratch copy of a six-child folder (children untouched by checksum, validator FAIL to OK); findings folded in (child and grouping detection, dormancy vs one-row-per-child, layer classes, card header and unknown-purpose rule, existing INDEX handling).

- Skill `dna:agentize` (+ `references/agents-template.md`): gives an existing project the tiny layer (router `AGENTS.md`, thin `CLAUDE.md` pointer, `.agents/status.md` seeded from README and git, inferred facts listed as open questions). Restructures a long `AGENTS.md` into a router after archiving the original verbatim to `.agents/archive/`. One independent run on a scratch copy of a real project (existing stub AGENTS.md/CLAUDE.md) passed validator 1 FAIL to 0; its findings were folded in (keep-branch appends routes and commands, strays left alone, language rule, CLAUDE.md pointer wording). A second run on a bloated 8.6 KB AGENTS.md (Crytek SandboxLLM copy) lost no text; its findings added a rule definition, a make-room order, the standard-stage target, an 8 KB budget for standard nodes and fixed archive wording.

- Skill `dna:handoff` (living + directional handoffs; write and consume modes; `references/templates.md`),
  draft; one independent subagent run (write to a child node, consume, archive, reply) passed and its
  ambiguities were fixed; trigger check 3/4 on natural prompts (the 4th is the intended throwaway-doc case). Distinct from the third-party `handoff` skill, which writes a throwaway doc to temp.

- `.gitignore`: excludes the owner's installed third-party skills (`.agents/skills/`, `.claude/`,
  `skills-lock.json`) per the no-vendoring decision; first commit of the repo.
- Skills `dna:status` (read-only recall) and `dna:save-state` (write half, with `references/routing.md`
  and `references/status-template.md`), draft. Tested by three independent subagents on scratch
  copies (Crytek layer for status; a tiny POC and a standard project with a real commit for
  save-state); their feedback was folded into both SKILL.md files (tiny quick path, epic
  threshold, domain handling, validator summary, budget-overflow rule). Description trigger loops
  (3 iterations each) gave NO signal: every positive query scored 0/3 triggers in all iterations,
  so the original descriptions are kept and the proposed rewrites were not applied. A real check
  afterwards (`claude -p --plugin-dir plugins/dna`, 5 prompts) triggered the right skill 4/4 on
  natural requests and nothing on a git-status near-miss, so the loop harness was the problem,
  not the descriptions. Not done: broader trigger set, hooks. Decision on commits in CONTEXT.md. Removed
  `plugins/dna/skills/.gitkeep`.

### Added

- `plugins/dna/references/layer-contract.md`: the dna layer contract (file set, ownership,
  byte budgets, growth stages tiny/standard/mature/domain, read/write rules, hook limits,
  token-cost rationale). Every project carries its own `AGENTS.md` and `.agents/`; `.memory/`
  appears when it grows. Decisions in CONTEXT.md. Not done: no skill or hook written; the
  workspace `~/Code/AGENTS.md` §2 amendment is outside this repo.
- `plugins/dna/scripts/validate_layer.py`: stdlib-only, read-only validator (budgets, `when:`
  headers, naming, index coverage, stage detection, `--legacy`, `--json`). Run against Crytek
  (fails on its 24 KB status file, as intended), AI/prompt-spine and a tiny fixture.

### Changed

- Repo moved from `~/Code/dnangelus/ai-skills` to `~/Code/dna/ai-skills`; `dnangelus/` removed.
  Layout is now `plugins/<prefix>/skills/<skill>/` (was top-level `skills/`). `AGENTS.md` and
  `CONTEXT.md` updated; decisions in CONTEXT.md. Workspace `CLAUDE.md` and `.memory/INDEX.md`
  paths fixed. README still describes the old layout (not updated yet).

### Added

- `ROADMAP.md`: resolved decisions, build order (layer contract first) and the Session 0 brief.
- Marketplace scaffold: `.claude-plugin/marketplace.json` (plugins `dna` and third-party
  `mattpocock-skills` via `source: github`) and `plugins/dna/.claude-plugin/plugin.json`. No
  skills written yet; `plugins/dna/skills/` is empty. `pla` plugin deliberately not created yet.
- `ROADMAP.md` — ten candidate skills ranked from mining 1,432 prompts of past sessions, plus
  working-style notes and open questions. Draft, not yet confirmed by owner.
- `CHANGELOG.md` — this file, backfilled with the repo's history to date.
- Changelog upkeep is now a repo rule in `AGENTS.md`: a change is incomplete until its entry
  is written.

## [0.0.1] — 2026-08-18

Repo initialized as a blank sheet: a place to collect the AI skills in daily use, with one
source of truth across agents and machines.

### Added

- `package.json` — metadata only (name `ai-skills`, MIT, repo `DNAngeluS/ai-skills`,
  `main: AGENTS.md`). No build, no dependencies; the `test` script is a placeholder that
  exits 1 by design.
- `AGENTS.md` — canonical provider-neutral rules: the `skills/<name>/SKILL.md` +
  `references/` / `scripts/` / `evals/` layout, mandatory frontmatter, keep `SKILL.md` short
  and lazy-load the rest, stay provider-neutral, ground skills in a project's own files, no
  client-confidential material, and index every skill you add.
- `CONTEXT.md` — purpose, dated decisions log, the skill index table (empty at creation), the
  list of user-scope skills that are candidates to migrate in, and open questions.
- `CLAUDE.md` — thin Claude Code pointer to `AGENTS.md`, plus Claude-only mechanics:
  symlink-don't-copy for live testing, `/<skill-name>` invocation, `skill-creator` for
  scaffolding.
- `README.md` — human-facing entry point: what a skill is, install-by-symlink commands, how to
  add one, license.
- `skills/` — empty directory awaiting the first migrated skill.

### Decided

- Multi-agent by default: rules live in `AGENTS.md`, provider files are thin pointers.
- Four root docs with distinct audiences (agents / Claude / project context / humans).
- Skills are directories, not single files, so they symlink into an agent's skills path
  unmodified.

Full reasoning: [CONTEXT.md § Decisions](CONTEXT.md#decisions).

### Not done

- No git repository initialized yet, despite `package.json` naming a GitHub remote.
- `khem-project-docs` and `plan-to-board` still live only at user scope under
  `~/.claude/skills/`; migration is pending a scrub of client-facing material.
