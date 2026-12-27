"""Offline subprocess double for claude -p."""
import json
import os
from pathlib import Path
import sys
import time

args = sys.argv[1:]
mode = os.environ["FAKE_MODE"]
sid = args[args.index("--resume")+1]
out = Path(os.environ["YANHUANCHAO_CLONE"])
prompt = sys.stdin.buffer.read().decode("utf-8")
assert prompt and "-p" in args and "--strict-mcp-config" in args
assert args[args.index("--tools")+1] == "Read,Grep,Glob,Write,Edit"
assert args[args.index("--permission-mode")+1] == "dontAsk"
assert not any(x in os.environ for x in
               ("CLAUDECODE", "CLAUDE_CODE_CHILD_SESSION", "CLAUDE_CODE_HOST_SESSION_ID"))
assert str(out) in args and any(x.startswith("Write(//") for x in args)
if mode == "timeout":
    time.sleep(10)
if "--fork-session" in args:
    print(json.dumps({} if mode == "noid" else {"session_id":sid if mode == "same" else "forked"}))
    sys.exit()
if mode in ("fail", "outside"):
    print(json.dumps(dict(session_id=sid, is_error=mode == "fail", result="failed",
                          permission_denials=["Write"] if mode == "outside" else [])))
    sys.exit()
if mode == "repair":
    if (out / "read.json").exists():
        assert sid == "updated" and "Missing" in prompt
        mode = "ok"
    else:
        mode = "missing"
page = (Path(__file__).resolve().parents[1] / "templates/handoff.md").read_text(encoding="utf-8")
page = page.replace("-->", "-->\n- Checked")
if mode == "missing":
    page = page.replace("<!-- yhc:first -->", "")
if mode == "duplicate":
    page += "\n<!-- yhc:first -->"
names = [p.name for p in out.parent.glob("material*.md")]
letters = [dict(text="letter", due="+2h", void=[])]
if mode == "badletter":
    letters.append(dict(text="bad", due="unknown", void=[]))
for name, value in {"handoff.md":page, "letters.json":json.dumps(letters),
                    "fate.md":"- old | change | checked", "maybe_missed.md":"- Review recent work",
                    "read.json":json.dumps(names[:-1] if mode == "unread" else names)}.items():
    (out / name).write_bytes(value.encode())
print(json.dumps(dict(session_id="updated", is_error=False, subtype="success")))
