<!-- when: crew is about to brief a worker or a lead, or to close a task with a cheap check -->
# Briefs and reports

An agent below the orchestrator starts with none of its context and none of its rules. A brief is complete when a stranger could do the job from it alone.

## The block (paste into every brief, unchanged)

```text
RULES FOR THIS JOB
1. Do the one job below and nothing else. If it is done or impossible, stop and report.
2. Read before you change or test anything.
3. Write only inside the write scope named below. Keep your own files in your scratch folder.
4. Edit with small targeted replacements. Never rewrite, restore, stash or revert a file.
5. Never push, force git, move HEAD, or delete anything you did not create.
6. Do not run the commands listed as forbidden. Do not regenerate files. If a tool is denied, use another way inside these rules or report it; never work around a refusal.
7. Stay inside the test budget. Run only what your change touches.
8. Measure numbers; if you estimate one, mark it "estimate". Use absolute dates.
9. Stop every process you started and say what still runs.
10. Report in the shape below, within its length limit. Your report will be checked.
```

## Fields the brief adds

| Field | Content |
|---|---|
| Job | The one row: goal and why, in two or three lines |
| Paths | Exact paths; if working on a copy, where the copy is |
| Write scope | The files or directory it may change, or "read-only" |
| Scratch | A private folder for this agent only. A shared one lets one agent overwrite another's report |
| Forbidden commands | Anything that regenerates, deploys, migrates or deletes in this project, by name |
| Test budget | A time limit and "only what was touched". Full suites belong to an audit the user calls |
| Tier | cheap, mid or top, with the reason if not cheap |
| Done when | The observable result |
| For a hard fault | How general the fault is, and the causes already proven wrong |

Before any fix, the agent writes two or three possible causes and the quickest check that would prove each one wrong. A failed fix removes its cause from the list.

## Report shape

Five parts, in this order, under 40 lines unless the brief says otherwise:

1. **Changed:** what was changed, by path. "Nothing" for a read-only job.
2. **Ran and saw:** the commands and what they showed. Read the log before the output: a clean result can be a silent failure. Say which binary or version actually ran.
3. **Not checked:** what was skipped, assumed or out of reach. This part is mandatory; "nothing" must be true.
4. **Left:** what remains of the job.
5. **Needs the user:** decisions or approvals, or "nothing".

Two additions when they apply:
- Every number says **measured** or **estimate**. Disk sizes count hard links once.
- Anything proposed for deletion carries a **dependents** line: who else points at it, and how that was checked.

## Lead brief

A lead gets the same block and fields, plus:
- The sub-problem it owns and the single result it must return (for example one verified table).
- Permission to brief workers, each with this same block and a narrower write scope inside the lead's own.
- The duty to verify its workers before reporting: numbers re-measured, safety claims checked against dependents.
- A hard limit on its report (about 2 KB plus paths to evidence). Raw worker reports stay in its scratch folder, referenced by path, never pasted upward.

## Closing a task without the full suite

For work that changed files (skip it for a read-only or report-only job): one to three short cheap agents, read-only, each reporting in the shape above:
- **Diff reader:** does the change do what the row says, and only that?
- **Neighbours:** who else uses what was touched, and does it still work for them?
- **User:** try the change for real, once, as a user would.

A tool that launches things needs one real start and stop, not only a dry run. Their reports are claims: check what you will repeat.

## Where the files go

Reports and evidence go under `.agents/runs/`, referenced by path and never read whole. Keep that folder out of git, and say in your final report what you left there. A brief worth keeping is a task card (`.agents/tasks/TASK-<epic>-<nn>.md`); a throwaway brief lives only in the message that carried it.
