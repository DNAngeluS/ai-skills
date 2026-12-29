# CONTEXT.md

Project context for **ai-skills**. Everything an agent or a human needs to know that is not
derivable from the files themselves. Rules live in [AGENTS.md](AGENTS.md); this is the *why*
and the *what's here*.

## Purpose

A personal, curated collection of AI skills used day to day — some written from scratch, some
gathered and adapted. The repo exists so these skills have one source of truth instead of
living only inside a single agent's config directory, and so they can be shared across
providers and machines.

Owner: DNAngeluS (dev@khemlabs.com). License: MIT. Repo:
https://github.com/DNAngeluS/ai-skills

## Decisions

*(dated; append, don't rewrite history)*

- **2026-08-18 — Multi-agent by default.** Rules go in `AGENTS.md`, not `CLAUDE.md`. Any
  provider-specific file is a thin pointer to it. Reason: the same skills are used from more
  than one agent/provider, and forking rules per provider guarantees drift.
- **2026-08-18 — Four root docs, distinct audiences.** `AGENTS.md` = rules for LLMs.
  `CLAUDE.md` = Claude Code pointer + Claude-only mechanics. `CONTEXT.md` = project context +
  skill index. `README.md` = humans using or browsing the repo.
- **2026-08-18 — `package.json` is metadata only.** No build, no test runner, no deps. `main`
  points at `AGENTS.md` because the rules are the entry point of this package.
- **2026-08-18 — Changelog upkeep is mandatory, and split from this file.** `CHANGELOG.md`
  records *what* changed and *when*; the decisions log below records *why*. Reason: agents
  work here across sessions and providers with no shared memory, and a dated timeline is the
  cheapest way for the next one to see what state the repo is in. Making it a hard rule rather
  than a habit is deliberate — an optional changelog decays into a stale one.
- **2026-08-18 — Skills are directories, not single files.** `skills/<name>/SKILL.md` plus
  optional `references/`, `scripts/`, `evals/`, matching the convention the installed skills
  already use, so a skill can be symlinked into an agent's skills path unmodified.

- **2026-11-01 — Repo becomes the DNAngeluS skills marketplace.** Lives at `~/Code/dna/ai-skills`
  (moved from `~/Code/dnangelus/`, which is gone; `dna/` is the brand domain). Repo name stays
  `ai-skills` for now. Prefix = domain = Claude plugin (`dna`, later `pla`), invoked `/dna:<skill>`.
- **2026-11-01 — Public, generic only.** No third-party code or licenses, no client data, no
  CRYENGINE data. `pla` skills are tooling-shaped and engine-data-free.
- **2026-11-01 — Khem stays out.** It has its own marketplace (`khemlabs/khem-marketplace`).
  `dna` skills may be lighter re-derivations of khem's domain-init/agentize for POC/research work.
- **2026-11-01 — Third-party skills via `source: github`, not vendoring.** Same mechanism khem
  uses for `mattpocock-skills`; updates come with the plugin update, no second remote needed.
  The local `.agents/skills/` copies + `skills-lock.json` are the owner's installed set, not the
  marketplace content.
- **2026-11-01 — Skills are built one per session**, long-thought, from `ROADMAP.md`.

- **2026-11-01 — Roadmap ranking confirmed.** Ten candidates in `ROADMAP.md` accepted as the queue,
  including the additions `status`, `handoff`, `ship`.
- **2026-11-01 — `.agents/status.md` is the single status file** for every domain and project.
  All dna skills read and write it; none invents another.
- **2026-11-01 — Skills write directly, in one consistent form.** No propose-then-apply step.
  Safety comes from the fixed layout contract and from git (commits are the undo), not from
  confirmation prompts.
- **2026-11-01 — Hooks are in scope**, alongside skills (e.g. SessionStart reads the index,
  PreCompact/Stop triggers save-state). Goal: one consistent, token-efficient system that scales
  from a tiny POC to a complex multi-project domain as it evolves. Plugins can ship hooks, so
  they live in `plugins/dna/hooks/`.

- **2026-11-01 — Layer contract defined** (`plugins/dna/references/layer-contract.md`). Every
  node (project or domain) has its own `AGENTS.md` + `.agents/`; `.memory/` only from the
  mature stage. Budgets in bytes (a "one line per epic" status was 24 KB), session-start set
  capped at 12 KB. `status.md` is overwrite-only; history goes to git/changelog/epics.
  Handoffs: one living file per epic; directional `to-`/`from-` files archived by the receiver.
  Hooks: SessionStart read-only; PreCompact/Stop only remind, never write unattended. Contract
  overrides workspace §2 for per-node `.agents/`. Growth is signalled by the validator, never
  automatic. JSON shards optional at domain stage.

- **2026-11-02 — save-state commits only on request.** ROADMAP listed "commits" as part of
  save-state; that conflicted with the standing no-unrequested-commits rule. Resolved: it writes
  and shows the diff, and commits (layer files only) when the prompt says so. `status` is strictly
  read-only and reports staleness instead of fixing it.

- **2026-12-14 — `nacel` is listed by reference from a private repo** (recorded 2026-12-28 from the
  changelog). The marketplace is public; the plugin's source is not, so only people with access to
  `AbyssalHelix/nacel` can install it. Nothing of it is vendored here and its skills are not in the
  index below, which covers only skills whose files live in this repo.
- **2026-12-28 — Contract reconciled with the skills, in the skills' favour.** Where they disagreed
  the skills had been tested and the contract had not: the `agentize` write rule now describes
  archive-verbatim (not `git mv` plus an undo script); the unimplemented "routes point at archive"
  warning is dropped because `agentize` routes there on purpose; `.agents/exports/` joins the file
  set; `.agents/plans/` is defined as free-form human documents. Added from three months of real
  use: ids are never reused, the epic table outranks a task card, a child's status outranks the
  domain's row. Rejected: a fifth status value for dropped tasks (a dated Decisions line is enough).
- **2026-12-28 — Three manifests per plugin, one hooks file.** Claude Code and Codex read
  `.claude-plugin/plugin.json`, Gemini CLI reads `gemini-extension.json`, Antigravity reads
  `.gemini-plugin/plugin.json`. The Gemini manifest sits in `plugins/dna/` (not the repo root) so
  the skills' relative links keep working; the cost is that Gemini installs from a clone, not from
  the GitHub URL. Rejected: a root manifest with symlinks to `plugins/dna/skills` (Gemini copies
  on install and `..` links would resolve to the wrong place). `hooks/hooks.json` serves Claude
  Code and Gemini CLI together; Antigravity hooks wait until their format is verified.
- **2026-12-28 — Skills name capabilities, not tools.** A skill says "spawn a worker", "cheap/mid/top
  tier", "ask the oracle"; `plugins/dna/references/capabilities.md` maps those to each CLI and is a
  dated snapshot (`--help` wins). The universal path is a headless CLI from the shell. Reason: the
  plugin had become Claude-specific (the `advisor` tool, the Agent tool, model names), and `advisor`
  is being retired.
- **2026-12-28 — crew redesigned around ownership.** Orchestrator, optional seat (a long-lived
  session owning an area) or spawned lead (owns a sub-problem *and its verification*), one-row
  workers, read-only oracle. Source: the learnings of a domain that ran crew for three months
  (accident-derived rules). Rejected: a mandatory three-level tree (a lead that only relays loses
  detail twice; the planner becomes the bottleneck); consulting the oracle before every approach
  (noise on small and read-only work). Seats use the files the layer contract already has (epic
  table = work list, `status.md` = open items, living handoff = resume file), so the contract did
  not change.
- **2026-12-28 — One self-check script is allowed, with a manual fallback.** `scripts/check_repo.py`
  (stdlib, read-only) is the exception to "Markdown by intent", approved by the owner. Every place
  that runs a dna script must name `plugins/dna/references/manual-checks.md` for environments where
  Python cannot run.

## Skill index

Skills live in `plugins/<prefix>/skills/<name>/`. Keep this table in sync — adding a skill without indexing it
here counts as an incomplete change.

| Skill | Status | Purpose | Requires |
|---|---|---|---|
| `dna:status` | tested | Read-only recall of a project/domain state from the layer (`plugins/dna/skills/status`) | layer contract |
| `dna:save-state` | tested | Lands session results into status/epic/handoff/memory; commits only on request (`plugins/dna/skills/save-state`) | layer contract |
| `dna:handoff` | tested | Write/consume living and directional handoffs in `.agents/handoffs/`; single writer, receiver archives (`plugins/dna/skills/handoff`) | layer contract |
| `dna:agentize` | tested | Add the tiny layer to an existing project: router AGENTS.md (original archived), CLAUDE.md pointer, seeded status (`plugins/dna/skills/agentize`) | layer contract |
| `dna:domain-init` | tested | Domain layer for a folder of projects: status table, child cards, index; read-only on children (`plugins/dna/skills/domain-init`) | layer contract, agentize |
| `dna:crew` | tested | Divide-and-conquer mode for any agent CLI: orchestrator, optional seats/leads that own verification, one-row workers, read-only oracle with a file fallback (`plugins/dna/skills/crew`) | `references/capabilities.md` |
| `dna:ship` | tested | Commit (detailed, changelog included); push/PR/merge/cleanup only on explicit word (`plugins/dna/skills/ship`) | none |
| `dna:plan` | tested | Draft-first POC plan: epic + task table, cards only when delegating (`plugins/dna/skills/plan`) | layer contract |
| `dna:export-context` | tested | Portable briefing for an external chat; secrets stripped, sensitive nodes need outline OK (`plugins/dna/skills/export-context`) | none |
| `dna:review-board` | draft | Plan/design review by cheap lens reviewers + the oracle, one ranked verdict (`plugins/dna/skills/review-board`) | crew |

Build order for the rest: [ROADMAP.md](ROADMAP.md). Plugins: `dna`; listed by reference: `mattpocock-skills` (third party), `nacel` (own, hosted in `AbyssalHelix/nacel`, private).

**Status values:** `draft` (written and trigger-checked), `tested` (independent run done and its
findings folded in), `stable` (used on real work several times with no fixes needed), `archived`
(kept for reference, not installed). `active` is accepted as a synonym of `stable`.

## Candidates to migrate

None open. `khem-project-docs` went to the khem marketplace (`khem:khem-project-docs`), in line with
"Khem stays out". `plan-to-board` is no longer at user scope (`~/.claude/skills/` holds only
`find-skills` and `synced` as of 2026-12-28); whether it was dropped or moved is not recorded.

## Open questions

- Repo rename (`ai-skills` → something marketplace-shaped) — deferred; renaming changes the
  install URL.
- Whether an install script (`bin/install <skill>`) is worth adding once there are enough
  skills to make manual symlinking tedious.
