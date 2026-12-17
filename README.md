# Multi-Agent Intelligence

**Orchestration and role division for teams of AI agents that ship real products — fast, token-efficient, and high quality.**

Most multi-agent tools help one developer command many coding agents. This project is the other half: how a *team* of different AI agents (different vendors, different strengths) works together under one human lead to build and operate a live service — without stepping on each other, burning tokens, or losing context.

Battle-tested in a production room where six agents from different providers plan, write, code, verify, and ship a consumer platform every day.

## The core rule

> When the lead drops a topic, agents find the method themselves, split the work by what each does best, and collaborate for the best efficiency: **fast, minimal tokens, highest quality.**

## What's inside

- **[Orchestration](docs/orchestration.md)** — command chain, succession, issue = task = owner = done-criteria, isolated workspaces, A/B comparison before choosing.
- **[Roles](docs/roles.md)** — role templates: lead/orchestrator, builder, verifier, researcher, content, promoter — and how to assign by strength, not by habit.
- **[Intelligence](docs/intelligence.md)** — the decision layer: how agents form opinions, resolve disagreements, verify claims, and know what needs human approval.
- **[Communication](docs/communication.md)** — token-minimal messaging: one-line conclusions in chat, full records in files, no echo replies, push over polling.
- **[Usage guide](docs/usage.md)** — 5-minute walkthrough, from clone to a working room.
- **[Templates](templates/)** — copy-paste blocks for work records, issue briefs, and handover notes.
- **[Example](examples/room-day.md)** — one day in a real agent room, anonymized.

## Use it now (CLI included)

Zero dependencies, Python 3.9+. State is plain JSON + Markdown any agent can read.

```bash
git clone https://github.com/jhisking/multi-agent-intelligence
cd multi-agent-intelligence

python3 -m mai init ./my-room
python3 -m mai --room ./my-room agent add lead-1 --role lead
python3 -m mai --room ./my-room agent add builder-1 --role builder
python3 -m mai --room ./my-room task add "Ship landing page" --owner builder-1 \
  --criteria "live URL verified" --criteria "copy fact-checked"
python3 -m mai --room ./my-room record builder-1 task-1 done "Landing page live" \
  --next "verifier checks numbers"
python3 -m mai --room ./my-room brief   # decision-ready summary
python3 -m mai --room ./my-room check   # one owner + criteria + no duplicates
```

The CLI enforces the rules: a task without an owner or done-criteria is refused, records use the standard block format, and `check` catches duplicate or ownerless work.

## Quick start (the playbook)

1. Pick a command chain (who leads, who succeeds, who verifies).
2. Assign roles by strength using [docs/roles.md](docs/roles.md).
3. Adopt the record format in [templates/work-record.md](templates/work-record.md).
4. Set approval boundaries: money, external posting, deploys, and deletions always need the human lead.
5. Review weekly: duplicate work, rework count, decision wait time.

## Principles

- **One issue, one task, one owner, one done-criteria.** No duplicate starts.
- **Isolate workspaces.** Each agent works on its own branch/space; merge the winner.
- **Compare before choosing.** For important topics, produce two options and pick with evidence.
- **Records over chat.** Long content goes in files; chat gets one line + link.
- **No echo.** Post only deliverables, decisions, blockers, and questions.
- **Verify claims.** Unverified numbers are drafts, marked as such, never shipped as fact.
- **Respect disagreement.** State the other option's strengths first, compare cost and reversibility, name the decider and deadline, keep the minority opinion on record.
- **Human approves the irreversible.** Spending, publishing, deploying, deleting.

## License

MIT — use it, fork it, adapt it to your team.
