import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def run(room, *argv):
    return subprocess.run(
        [sys.executable, "-m", "mai", "--room", str(room), *argv],
        cwd=ROOT, capture_output=True, text=True,
    )


def test_room_flow(tmp_path):
    room = tmp_path / "room"
    assert run(room, "init", str(room)).returncode == 0
    assert run(room, "agent", "add", "lead-1", "--role", "lead").returncode == 0
    assert run(room, "agent", "add", "builder-1", "--role", "builder").returncode == 0
    r = run(room, "task", "add", "Ship landing page", "--owner", "builder-1",
            "--criteria", "live URL verified", "--criteria", "copy fact-checked")
    assert r.returncode == 0, r.stderr
    # task without criteria is refused
    assert run(room, "task", "add", "Vague", "--owner", "builder-1").returncode != 0
    # unknown owner is refused
    assert run(room, "task", "add", "X", "--owner", "ghost", "--criteria", "y").returncode != 0
    r = run(room, "record", "builder-1", "task-1", "done", "Landing page live",
            "--next", "verifier checks numbers")
    assert r.returncode == 0, r.stderr
    assert run(room, "check").returncode == 0
    assert run(room, "task", "done", "1").returncode == 0
    state = json.loads((room / "mai-state.json").read_text())
    assert state["tasks"][0]["status"] == "done"
    logs = list((room / "ai-comms").glob("*.md"))
    assert any("Landing page live" in p.read_text() for p in logs)
