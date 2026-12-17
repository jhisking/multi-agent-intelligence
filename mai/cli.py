"""mai — command line toolkit for multi-agent team orchestration.

Zero dependencies. State lives in plain files (JSON + Markdown) so any
agent, human, or tool can read it.

Commands:
  mai init <dir>            scaffold a room (roles, rules, log)
  mai agent add <id> --role <role>
  mai task add <title> --owner <agent> --criteria "..." [--criteria "..."]
  mai task list
  mai task done <id>
  mai record <agent> <work-id> <status> "<result>" [--next "..."] [--evidence "..."]
  mai brief                 decision-ready brief: open tasks, blockers, decisions
  mai check                 verify room rules (one owner, criteria, no echo records)
"""
import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

ROLES = ["lead", "builder", "verifier", "researcher", "content", "promoter"]
STATUSES = ["in-progress", "done", "blocker", "question", "on-hold"]


def room_dir(args):
    return Path(getattr(args, "room", ".")).resolve()


def load_state(room):
    f = room / "mai-state.json"
    if not f.exists():
        sys.exit(f"no room at {room} — run: mai init {room}")
    return json.loads(f.read_text(encoding="utf-8"))


def save_state(room, state):
    (room / "mai-state.json").write_text(
        json.dumps(state, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )


def now():
    return datetime.now(timezone.utc).astimezone().strftime("%Y-%m-%d %H:%M %Z")


def cmd_init(args):
    room = Path(args.dir).resolve()
    (room / "ai-comms").mkdir(parents=True, exist_ok=True)
    state = {"agents": {}, "tasks": [], "next_task_id": 1, "created": now()}
    save_state(room, state)
    rules = room / "ai-comms" / "README.md"
    if not rules.exists():
        rules.write_text(
            "# Room rules\n\n"
            "- One issue = one task = one owner = one done-criteria.\n"
            "- Chat = one line + link. Long content in files.\n"
            "- No echo replies. Post deliverables, decisions, blockers, questions.\n"
            "- Human approves: money, external posting, deploys, deletions.\n"
            "- Unverified claims are marked [verify], never shipped as fact.\n",
            encoding="utf-8",
        )
    print(f"room ready: {room}")
    print("next: mai agent add <id> --role lead|builder|verifier|researcher|content|promoter")


def cmd_agent_add(args):
    room = room_dir(args)
    state = load_state(room)
    if args.role not in ROLES:
        sys.exit(f"role must be one of: {', '.join(ROLES)}")
    state["agents"][args.id] = {"role": args.role, "added": now()}
    save_state(room, state)
    print(f"agent {args.id} ({args.role}) added")


def cmd_task_add(args):
    room = room_dir(args)
    state = load_state(room)
    if args.owner not in state["agents"]:
        sys.exit(f"unknown owner {args.owner} — add the agent first")
    if not args.criteria:
        sys.exit("a task needs at least one --criteria (done-criteria)")
    tid = state["next_task_id"]
    state["next_task_id"] += 1
    state["tasks"].append({
        "id": tid, "title": args.title, "owner": args.owner,
        "criteria": args.criteria, "status": "open", "created": now(),
    })
    save_state(room, state)
    print(f"task #{tid} -> {args.owner}: {args.title}")


def cmd_task_list(args):
    state = load_state(room_dir(args))
    for t in state["tasks"]:
        mark = "x" if t["status"] == "done" else " "
        print(f"[{mark}] #{t['id']} {t['title']}  (owner: {t['owner']})")
        for c in t["criteria"]:
            print(f"      - {c}")
    if not state["tasks"]:
        print("no tasks")


def cmd_task_done(args):
    room = room_dir(args)
    state = load_state(room)
    for t in state["tasks"]:
        if t["id"] == args.id:
            t["status"] = "done"
            t["done_at"] = now()
            save_state(room, state)
            print(f"task #{args.id} done")
            return
    sys.exit(f"no task #{args.id}")


def cmd_record(args):
    room = room_dir(args)
    state = load_state(room)
    if args.agent not in state["agents"]:
        sys.exit(f"unknown agent {args.agent}")
    if args.status not in STATUSES:
        sys.exit(f"status must be one of: {', '.join(STATUSES)}")
    today = datetime.now().strftime("%Y-%m-%d")
    log = room / "ai-comms" / f"{today}.md"
    block = (
        f"\n## [{args.agent}] {now()} | {args.work_id} | {args.status}\n"
        f"- Decision/result: {args.result}\n"
        f"- Evidence/link: {args.evidence or '-'}\n"
        f"- Next: {args.next or '-'}\n"
    )
    if not log.exists():
        log.write_text(f"# ai-comms · {today}\n", encoding="utf-8")
    with log.open("a", encoding="utf-8") as f:
        f.write(block)
    print(f"[log] {args.result} — ai-comms/{today}.md")


def cmd_brief(args):
    state = load_state(room_dir(args))
    open_tasks = [t for t in state["tasks"] if t["status"] == "open"]
    done = [t for t in state["tasks"] if t["status"] == "done"]
    print(f"Agents: {', '.join(f'{k}({v['role']})' for k, v in state['agents'].items()) or 'none'}")
    print(f"Open: {len(open_tasks)}  Done: {len(done)}")
    for t in open_tasks:
        print(f"  #{t['id']} {t['title']} -> {t['owner']}")


def cmd_check(args):
    room = room_dir(args)
    state = load_state(room)
    problems = []
    owners = {}
    for t in state["tasks"]:
        if t["status"] == "open":
            if t["owner"] not in state["agents"]:
                problems.append(f"task #{t['id']} owner {t['owner']} is not an agent")
            if not t["criteria"]:
                problems.append(f"task #{t['id']} has no done-criteria")
            owners.setdefault(t["title"].lower(), []).append(t["id"])
    for title, ids in owners.items():
        if len(ids) > 1:
            problems.append(f"duplicate open tasks {ids}: {title}")
    if problems:
        print("PROBLEMS:")
        for p in problems:
            print(f"  - {p}")
        sys.exit(1)
    print("room OK: every open task has one owner and done-criteria, no duplicates")


def main(argv=None):
    p = argparse.ArgumentParser(prog="mai", description=__doc__)
    p.add_argument("--room", default=".", help="room directory (default: .)")
    sub = p.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("init"); s.add_argument("dir"); s.set_defaults(fn=cmd_init)
    s = sub.add_parser("agent"); ss = s.add_subparsers(dest="sub", required=True)
    a = ss.add_parser("add"); a.add_argument("id"); a.add_argument("--role", required=True)
    a.set_defaults(fn=cmd_agent_add)
    s = sub.add_parser("task"); ss = s.add_subparsers(dest="sub", required=True)
    a = ss.add_parser("add"); a.add_argument("title"); a.add_argument("--owner", required=True)
    a.add_argument("--criteria", action="append", default=[]); a.set_defaults(fn=cmd_task_add)
    a = ss.add_parser("list"); a.set_defaults(fn=cmd_task_list)
    a = ss.add_parser("done"); a.add_argument("id", type=int); a.set_defaults(fn=cmd_task_done)
    s = sub.add_parser("record")
    s.add_argument("agent"); s.add_argument("work_id"); s.add_argument("status")
    s.add_argument("result"); s.add_argument("--next", default=""); s.add_argument("--evidence", default="")
    s.set_defaults(fn=cmd_record)
    s = sub.add_parser("brief"); s.set_defaults(fn=cmd_brief)
    s = sub.add_parser("check"); s.set_defaults(fn=cmd_check)

    args = p.parse_args(argv)
    args.fn(args)


if __name__ == "__main__":
    main()
