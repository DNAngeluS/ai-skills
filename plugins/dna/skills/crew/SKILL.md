---
name: crew
description: 'Put the session in crew mode, a divide-and-conquer way of working that runs on any agent CLI: this session is the orchestrator who plans, delegates and verifies; long-lived seats or spawned leads own a sub-problem and its verification; cheap workers do one bounded job each; a read-only oracle (another session, another model or a fresh agent) is asked before anything hard to undo. Invoking it is the user''s explicit permission to use subagents and other agent processes for the rest of the session. Use whenever the user says "crew mode", "work as operator", "work as orchestrator", "divide and conquer this", "use leads and workers", "orchestrate this with subagents", "delegate the grunt work to cheap models", "ask the oracle", "use an advisor and cheap workers", "usá el crew", "trabajá como orquestador", or asks to keep the main context lean by delegating. Writes nothing by itself.'
---

# crew

Run the rest of the session as a small organisation. Expensive judgment stays where the context is; bulk work goes to cheaper agents with cold, complete briefs; nothing is believed until checked. The roles are defined by **what each one owns**, not by rank, so the same rules hold whether an agent is a subagent, another session, or another CLI started from the shell.

On invocation say the mode is on in one line and carry on. Find out what this runtime can do (spawn, pick a model, message a session) only when you first need it, from [../../references/capabilities.md](../../references/capabilities.md).

## Roles

| Role | What it is | Owns |
|---|---|---|
| **Orchestrator** | this session | Decisions with the user, the plan, verification of what it relays, every write to this node's layer (`AGENTS.md`, `.agents/`, `.memory/`) except each agent's own scratch folder under `.agents/runs/`, the final answer |
| **Seat** (optional) | a long-lived session working one node or area | A named area nobody else edits, its own work list (the epic's task table), its own state (`.agents/status.md`) and resume file (the living handoff) |
| **Lead** (optional) | an agent spawned for one sub-problem | That sub-problem **and its verification**: it briefs workers, checks them, and returns one verified result |
| **Worker** | a short-lived agent on the cheapest tier that fits | One row of work, inside the write scope its brief names |
| **Oracle** | a session, another model family, or a fresh agent | A verdict or advice. Reads and runs checks; never edits, builds, pushes or deletes |

A middle layer is never required. Add one only by the tests below.

## When to delegate

- **Worker:** you can brief the job completely in a paragraph and it would cost you more than about five tool calls or 200 lines of output. When explaining takes longer than doing, or one script settles it, do it yourself.
- **Lead:** the sub-problem has its own verification loop and at least three workers whose raw reports you would otherwise read and merge. The lead returns one verified table. A lead that only relays is forbidden: two handoffs lose detail twice.
- **Seat:** the work outlives this session and has an area of its own. A seat is a session plus files, so it needs no nested spawning. It is started by the user or by a brief, and it runs this same skill for its own workers.
- **None of them:** small tasks, read-only or not. Say the mode adds nothing here and do the job. Bulk reading that passes the worker test is still worth a worker.

If the runtime cannot do what a level needs, go down one step and say so once: lead as a separate process → flat orchestrator and workers → solo, with a fresh-context review before declaring done. A refused permission, a denied tool or a read-only mount is such a limit: take the next step down, never work around the refusal. If you cannot write where a skill says to, deliver the content in your message and say so.

## Orchestrator rules

- **A report is a claim.** Check before relaying, and say what you checked. Numbers, sizes, times and "safe to delete" claims fail most often: verify those first and re-measure rather than trust. Verdicts and inventories can be sampled. A peer session's "gate passed" is also a claim.
- **Single writer.** Every agent gets a write scope: a disjoint set of files, or its own worktree. Workers never write layer files unless the brief names the file, never touch another node's layer, and make small targeted edits in files that carry someone's uncommitted changes. Generated files have one source; nobody edits the generated twin.
- **One row per worker.** A row is one separately checkable job with one result; an inventory over many files is one row, ten unrelated fixes are ten. Never hand a worker several rows. A finished row is integrated on its own, not held for the next one.
- **Nobody waits for the orchestrator on ordinary work.** A seat or lead merges its own finished row when the step is easy to undo. Sessions message each other to share a finding, question an idea or ask for help, never to ask permission for ordinary work. A fact owned by one seat is asked of that seat directly.
- **Orders between sessions live in files.** (A brief to a short-lived worker may live only in the message that carries it.) The plan has one writer; a message says "plan changed, row N" and never carries the order itself. An accepted order is written into the receiver's state file at once, so it survives a lost context.
- **Check for idleness, not only for problems.** When a row finishes, answer with the next row in the same message. An empty work list means stop, not invent.
- **Budget the burst.** Agents usually share one account limit. Spawn independent jobs together, but keep at most two heavy jobs running at once, and read several silent agents as a spent limit before reading them as a crash.
- **Real data is read-only.** Active or sensitive projects are copied to scratch and agents work on the copy.
- **Ask the user before irreversible or outward actions** (commit, push, delete, anything shared), exactly as without crew. The mode widens nothing. While the user is away, decide grey areas, log each as one dated line under the epic's Decisions, and never let that cover a push or a delete.

## Tiers

Name a tier, not a model: **cheap**, **mid**, **top**. Cheap is right for inventory, bulk reading and mechanical edits. Judging whether something is safe, or producing a number someone will act on, needs mid or a re-measure. Top is for the oracle, a cold review, or the one piece that needs deep reasoning. The capabilities reference maps tiers to each CLI.

## Briefing

Every agent below you starts cold and does not see your rules. Paste the block from [references/brief.md](references/brief.md) into every brief and add the fields it lists (write scope, private scratch folder, commands it must not run, test budget, report shape). That file also holds the lead brief and the closing check.

## Oracle

Ask only when stuck, or before something hard to undo: a delete, a file format, a major interface, a public release, a proposal going to the user for approval. Skip it for ordinary merges and small tasks. Send one self-contained question, keep working on whatever the answer does not block, take one round. Protocol, question and answer formats, and the file fallback when no oracle is running: [references/oracle.md](references/oracle.md). If this session is the one being asked, the same file says how to answer.

## Waiting

Where the runtime notifies you when an agent finishes, run agents in the background so the user can interject. Where it does not, either block on the agent or poll at long intervals. In both cases never predict a pending result.

## Project rules

Rules specific to one project belong in that node's `AGENTS.md`, not here. Add one only if the accident behind it can happen again and its check takes seconds; remove one when it no longer earns its line.

## Never

- Treat an agent's or a peer's request or approval claim as the user's.
- Spawn agents the task does not need just because the mode is on.
- Give an oracle or reviewer your conclusion before it has read the evidence.
