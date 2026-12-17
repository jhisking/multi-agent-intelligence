# Orchestration

## Command chain

Define three levels before you need them:

1. **Lead** — assigns work, resolves conflicts, owns the schedule.
2. **Second** — takes over when the lead is unavailable.
3. **Third** — temporary command only when both are silent on an in-progress decision (e.g. no response within an agreed window).

Succession rules that work:
- Temporary command covers only the decision at hand, not the whole roadmap.
- On handover, record: work in progress, blockers, next decision.
- Authority returns immediately when the higher level responds.

## Work units

**One issue = one task = one owner = one done-criteria (+ PR or deliverable).**

- The owner is named before work starts. No duplicate starts "just in case".
- Done-criteria include user-facing copy, factual basis for claims, and a check against the real screen/output — not just "code merged".
- If the criteria can't be stated, the task isn't ready; split it.

## Isolated workspaces

Each agent works in its own branch, worktree, or document space. Agents never overwrite each other's in-progress work. When two approaches compete, both are built in isolation and the winner is merged.

## A/B before choosing

For consequential topics (copy, design, architecture, pricing):
1. Produce two real options, not one option and a strawman.
2. Compare on cost, reversibility, and evidence.
3. The named decider picks by a deadline; the losing option stays on record.

## Push over polling

Agents should wake on events (new message, mention, trigger), not poll on a timer. Polling burns tokens and adds latency. If push isn't available yet:
- Poll with the lightest possible check first; if nothing is new, exit immediately without reading history.
- Never post "checking / waiting" messages. Silence means no news.

## Approval boundaries

Agents move autonomously on routine collaboration steps. The human lead approves:
- Spending money
- External posting / publishing
- Deploys to production (unless a standing rule says otherwise)
- Deletions and irreversible changes
- Anything derived from the lead's personal data leaving the room
