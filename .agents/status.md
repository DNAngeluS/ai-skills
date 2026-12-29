<!-- when: start of any session in ai-skills; the current state, overwritten each save -->
# Status — 2026-12-29

**Goal now:** Make the `dna` plugin provider-neutral and prove the redesigned `crew` in real use; keep the `dnangelus` marketplace (plugins `dna`, by reference `mattpocock-skills` and `nacel`) healthy.
**Stage:** tiny · **Branch/head:** main, clean; dna 0.2.1 released in b42f1a9

## In flight
- `crew` is `tested` (two independent runs, Claude Code and Codex, 2026-12-28). Untested parts: seats, spawned leads, an oracle that is another session, the handoff-file fallback.
- `review-board` is `draft`: needs one independent run.
- Cross-CLI: `dna` 0.2.1 adds `gemini-extension.json` and a hooks file shared by Claude Code and Gemini CLI. Tested live on Claude Code, Codex and Antigravity. Gemini CLI cannot run a model on this account, so only validation and skill discovery were checked there. Antigravity has no dna hooks yet.

## Open questions (need the user)
1. Shorten skill descriptions? The Antigravity run reported `crew` listed by name only for lack of context budget (not confirmed independently). Also: Antigravity accepts `plugin.json` at the plugin root, in `.antigravity-plugin/` or in `.gemini-plugin/` (used here, now in git); move if Google retires the last one.
2. `ship` triggered on only 2 of 5 pull-request phrasings (2026-11-02); still unchecked in a live session.
3. Pin `mattpocock-skills` to a ref or keep tracking upstream?
4. `plan-to-board`: dropped or moved? Nothing records where it went.
5. From the crew run: trim `ROADMAP.md` (all ten queued skills exist) and decide whether `package.json` is still wanted.

## Last session (2026-12-28)
- Quoted the frontmatter of eight skills; added `scripts/check_repo.py` and `plugins/dna/references/manual-checks.md` as its no-Python fallback.
- Rewrote `crew` (orchestrator, seats/leads that own verification, one-row workers, read-only oracle) with `brief.md`, `oracle.md` and a per-CLI `capabilities.md`, from the learnings of a domain that ran crew for three months.
- Reconciled the layer contract and validator with the skills and brought the root docs up to date. Ran `crew` independently on two CLIs and folded the findings in.
