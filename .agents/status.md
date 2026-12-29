<!-- when: start of any session in ai-skills; the current state, overwritten each save -->
# Status — 2026-12-28

**Goal now:** Make the `dna` plugin provider-neutral and prove the redesigned `crew` in real use; keep the `dnangelus` marketplace (plugins `dna`, by reference `mattpocock-skills` and `nacel`) healthy.
**Stage:** tiny · **Branch/head:** main, clean after the 0.2.0 release commit (parent cd3fa18)

## In flight
- `crew` is `tested` (two independent runs, Claude Code and Codex, 2026-12-28). Untested parts: seats, spawned leads, an oracle that is another session, the handoff-file fallback.
- `review-board` is `draft`: needs one independent run.
- Cross-CLI packaging: Gemini needs a real `gemini-extension.json`; `plugins/dna/.gemini-plugin/` is excluded by this checkout's `.git/info/exclude`, so it has never been committed. Hooks are Claude-specific. No trigger evals.

## Open questions (need the user)
1. Drop `.gemini-plugin/` and add a real Gemini extension manifest, or leave Gemini for later?
2. `ship` triggered on only 2 of 5 pull-request phrasings (2026-11-02); still unchecked in a live session.
3. Pin `mattpocock-skills` to a ref or keep tracking upstream?
4. `plan-to-board`: dropped or moved? Nothing records where it went.
5. From the crew run: trim `ROADMAP.md` (all ten queued skills exist) and decide whether `package.json` is still wanted.

## Last session (2026-12-28)
- Quoted the frontmatter of eight skills; added `scripts/check_repo.py` and `plugins/dna/references/manual-checks.md` as its no-Python fallback.
- Rewrote `crew` (orchestrator, seats/leads that own verification, one-row workers, read-only oracle) with `brief.md`, `oracle.md` and a per-CLI `capabilities.md`, from the learnings of a domain that ran crew for three months.
- Reconciled the layer contract and validator with the skills and brought the root docs up to date. Ran `crew` independently on two CLIs and folded the findings in.
