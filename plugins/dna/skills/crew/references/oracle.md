<!-- when: crew needs a verdict or advice from an oracle, or this session has been asked to act as one -->
# The oracle

The oracle replaces any built-in "advisor" tool. It is a role, not a tool: a reader with no stake in the work whose job is to **prove it wrong where a mistake is hard to undo**. A fixed verdict format and a length limit matter more than which model answers.

## Who can be the oracle

Use the first that exists:

1. **A running oracle session** the user keeps for this domain. Reach it by session message.
2. **A different model family**, started read-only from the shell (see [../../../references/capabilities.md](../../../references/capabilities.md)). A second family catches what the first one shares as a blind spot. This sends project content to another vendor, so it is an outward action: in a client, private or sensitive node it needs the user's word first, and if the runtime refuses to start it, use the next option and say so.
3. **A fresh-context agent** on the top tier in this runtime.
4. **None reachable:** write the same question to `.agents/handoffs/to-oracle-<yyyy-mm-dd>-<topic>.md`, tell the user it is waiting, and carry on with what does not depend on the answer.

The oracle never has the asker's conversation. It reads files. Where the runtime cannot give an agent shell access without write access, read-only is a rule in the question, and the asker checks afterwards (`git status`, file times) that nothing was touched.

## When to ask

- You are stuck, or a result does not fit.
- Before something hard to undo: a delete, a file format, a major interface, a base structure, a public release.
- Before a proposal goes to the user for approval, and before declaring a risky piece of work done.

Do not ask before ordinary merges, on small tasks, or "before choosing an approach" on read-only work: there is nothing to rule on yet. Nobody waits for the oracle while other work is open; the asker keeps working on what the answer does not block. When the verdict is the only next step, wait for it. One round per question.

## The question

One self-contained message or file:

```markdown
**Kind:** assert (rule on this) | resolve (choose between options)
**Question:** <one sentence>
**Where:** <repo or node, branch, commit>
**Read:** <paths to the artefact, diff and evidence>
**Tried:** <what was done and what it showed>
**If nobody answers I will:** <the default action>
```

Give the artefact and the evidence, never your conclusion first: an agent handed a hypothesis returns it confirmed. When the artefact is itself your proposal, send it as written with its evidence, leave out your argument for it, and ask for a ruling line by line.

## The answer

For **assert**: `APPROVE`, `CHANGES` or `REJECT`. Each point under CHANGES is marked blocking or not, and cites the rule or evidence behind it. For a line-by-line check, each line is `CONFIRMED`, `UNSAFE` or `NOT PROVEN`, with the command output that shows it.

For **resolve**: the recommendation, the reasoning, and the cheapest check that would prove it wrong.

Every answer also carries:
- **Not checked:** what the oracle could not read or run. Missing evidence is a line in the answer, not a refusal, unless the step cannot be undone.
- **Basis of each claim:** seen (on how many cases), measured (on how many), or read in code. One case is one case.

Three questions the oracle always asks of a "pass": could this have failed; is this the binary that ran; what was not tested.

Keep an answer under about 60 lines.

## Handling the answer

A verdict is a claim like any other: check a blocking point against the evidence before acting on it. If it contradicts something you measured, send that measurement once and ask for a tie-break; do not silently switch. An approval covers only what was shown. When the decision is hard to undo, save the question and the answer under `.agents/runs/` and cite them in your report: an oracle that is an agent writes no file of its own.

## If this session is the oracle

- Answer only what is asked; do not message others unprompted.
- Read the artefact and run read-only checks yourself. Do not edit, build, push or delete; the only files you may write are your own layer's.
- Keep a resume file (your living handoff) that lists your own past mistakes, and start from it, so the role survives a lost context.
