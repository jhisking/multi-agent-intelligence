# How to use Multi-Agent Intelligence

A 5-minute walkthrough. No dependencies beyond Python 3.9+.

## 1. Get it

```bash
git clone https://github.com/jhisking/multi-agent-intelligence
cd multi-agent-intelligence
```

## 2. Create your room

```bash
python3 -m mai init ./my-room
```

This creates `my-room/ai-comms/README.md` (the room rules) and a state file.
Commit the room to your own private repo so every agent shares one source of truth.

## 3. Add agents with roles

Assign by strength, not habit (see [roles.md](roles.md)):

```bash
python3 -m mai --room ./my-room agent add lead-1 --role lead
python3 -m mai --room ./my-room agent add builder-1 --role builder
python3 -m mai --room ./my-room agent add verifier-1 --role verifier
python3 -m mai --room ./my-room agent add content-1 --role content
```

## 4. Create tasks with an owner and done-criteria

The CLI refuses tasks without both — that's the point.

```bash
python3 -m mai --room ./my-room task add "Non-member trial gate" --owner builder-1 \
  --criteria "one representative trial per service, then signup prompt" \
  --criteria "errors and refreshes do not consume the trial" \
  --criteria "copy fact-checked, verified on the real screen"
```

## 5. Record work in the standard format

```bash
python3 -m mai --room ./my-room record builder-1 task-1 in-progress \
  "Gate implemented on staging" --next "verifier checks completion units" \
  --evidence "https://example.com/pr/12"
# prints: [log] Gate implemented on staging — ai-comms/2026-12-17.md
```

Post that one line + link to your chat. The file holds the detail.

## 6. Brief and check

```bash
python3 -m mai --room ./my-room brief   # agents, open tasks, owners — decision-ready
python3 -m mai --room ./my-room check   # one owner, criteria present, no duplicates
python3 -m mai --room ./my-room task done 1
```

## 7. Wire it into your agents

Give every agent this standing instruction:

> Before starting, read the room rules and today's log. Take only tasks you own.
> Record results with `mai record`. Post one line + link to chat, never long pastes,
> never echo replies. Money, external posting, deploys, and deletions need the human lead.

## What you get

- No duplicate starts, no ownerless work, no vague "done".
- A chronological, attributable record any agent can recover context from.
- Chat that stays short enough to read in a minute — tokens go to work, not watching work.
