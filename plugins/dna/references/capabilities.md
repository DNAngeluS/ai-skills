<!-- when: a dna skill needs to spawn an agent, choose a model tier, run read-only, or reach another session, and you do not know how this runtime does it -->
# Capabilities per agent CLI

dna skills name **capabilities**, not tools. This file maps each capability to the CLIs the owner uses. It is a dated snapshot, not a promise: flags change, so run `<cli> --help` before relying on a row, and where they disagree the CLI wins and this file is the bug.

## The universal path

Every capability below can be met by starting another agent CLI from the shell in the target directory, read-only where possible, with the brief as the prompt and the report captured to a file. Use the runtime's own subagent tool when it has one (cheaper, shares the sandbox); fall back to the shell when it does not, or when a different model family is wanted.

## Map

Checked against `--help` on 2026-12-28. "not checked" means look before using.

| Capability | Claude Code | Codex CLI 0.179 | Gemini CLI 0.49 | Grok Build 1.0 | opencode 1.18 |
|---|---|---|---|---|---|
| Headless run | `claude -p "<brief>"` | `codex exec "<brief>"` | `gemini -p "<brief>"` | `grok -p "<brief>"` | `opencode run "<brief>"` |
| Working directory | run from the directory | `-C <dir>` | run from the directory | `--cwd <dir>` | `--dir <dir>` |
| Choose a model | `--model` | `-m` | `-m` | `-m` | `-m provider/model` |
| Reasoning effort | `--effort` | not checked | not checked | `--reasoning-effort` | `--variant` |
| Read-only run | `--permission-mode plan` | `-s <mode>` (sandbox) | `--approval-mode plan` | `--permission-mode plan` | not checked |
| Machine-readable output | `--output-format json` | `--json`, `--output-schema` | `-o json` | `--output-format json`, `--json-schema` | `--format json` |
| In-process subagents | yes (subagent tool, per-agent model) | feature flag `multi_agent_v2`; check `codex features list` | not checked | yes (`--agents`, off with `--no-subagents`) | named agents (`--agent`) |
| Own worktree | per-agent isolation option | not checked | `-w` | `-w` | not checked |
| Continue a session | `-r <id>` | `codex resume`, `codex fork` | `-r` | `-r <id or title>` | `-s <id>`, `-c` |
| Message a running session | host app only | `codex queue --thread <id> --message` | not checked | not checked | not checked |
| Told when an agent finishes | yes for background subagents | not checked | not checked | not checked | not checked |

## Tiers

Skills say **cheap**, **mid**, **top**. Pick the model from what the CLI lists today (`opencode models`, `grok models`, the CLI's model picker), never from a name written in a skill. If the user has stated a mapping for this project, it is in the node's `AGENTS.md` and it wins. For in-process subagents, use the runtime's per-agent model option: the smallest model it offers is cheap, the largest is top; if it offers no choice, every agent runs on the session's model and the tier only decides how much you verify.

## When a capability is missing

| Missing | Do instead |
|---|---|
| Subagents | Start a headless CLI from the shell, or work solo with a fresh-context review at the end |
| Nested spawning (a lead with its own workers) | Run the lead as a separate headless process or session; otherwise go flat |
| Completion notice | Block on the process, or poll at long intervals |
| Session messaging | A directional handoff file in the receiver's `.agents/handoffs/` |
| A second model family | A fresh-context agent on the top tier of the one you have |
| Python for the dna scripts | [manual-checks.md](manual-checks.md) |

Never start an agent with auto-approval flags outside a sandbox or scratch copy, and never from a workspace root: always in the target project's directory.
