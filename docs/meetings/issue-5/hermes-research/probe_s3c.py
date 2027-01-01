"""S3c (Friday -> Saturday) trên hàm thật của Hermes v1.1.2. Không có model, không có Telegram.
python -B probe_s3c.py <hermes> <deps> <phần 1|2|3>   (PROBE_BASH = đường dẫn bash.exe)"""
import json, os, sys, tempfile, threading, time, pathlib
HERMES, DEPS, PART = sys.argv[1:4]
home, work = (pathlib.Path(tempfile.mkdtemp(prefix=p)) for p in ("hermes-home-", "s3c-"))
for k in [k for k in os.environ if k.startswith("HERMES_")]: del os.environ[k]
os.environ.update(HERMES_HOME=str(home), HOME=str(home), USERPROFILE=str(home), TERMINAL_CWD=str(work), HERMES_EXEC_ASK="1")
sys.path[:0] = [HERMES, DEPS]; os.chdir(work)
F = work / "auth-task.md"
line = lambda day: f"auth-task: due {day}\n"
day = lambda: F.read_text("utf-8").split()[-1]
n = 0
def cfg(approvers=None, only=False, mode="manual", timeout=20):
    global n; n += 1
    a = {"mode": mode, "timeout": timeout, "tools": {"write_file": "ask"}}
    if approvers is not None: a["approvers"] = approvers
    if only: a["approvers_only"] = True
    (home / "config.yaml").write_text(json.dumps({"approvals": a}), "utf-8")   # JSON là YAML hợp lệ
    os.utime(home / "config.yaml", (time.time() + 5 * n,) * 2)
cfg()
from approval import gate, context
from approval.tool_policy import tool_policy_block
from gateway.session_context import set_session_vars, clear_session_vars
from tools.builtin.files import tracking
from tools.builtin.files.tool import write_file_tool, read_file_tool
import pm.shell; pm.shell.bash = lambda: os.environ["PROBE_BASH"]              # chỉ để dùng Git Bash có sẵn
hooks = []; context._fire_approval_hook = lambda name, **k: hooks.append((name, k))
KEY = "agent:main:telegram:group:-100demo:t1"                                  # một thread nhóm dùng chung

class Turn(threading.Thread):
    """Một lượt: cổng chính sách, rồi handler write_file thật nếu cổng cho qua (đúng thứ tự dispatcher)."""
    def __init__(s, who, to): super().__init__(daemon=True); s.who, s.to, s.cards, s.up, s.block, s.result = who, to, [], threading.Event(), None, None
    def run(s):
        tok = set_session_vars(platform="telegram", chat_id="-100demo", chat_type="group", thread_id="t1", user_id=s.who, user_name=s.who, session_key=KEY)
        k = context.set_current_session_key(KEY)
        def card(d):   # thay cho adapter: thẻ hiện đủ nội dung thì mở nút Approve
            gate.restrict_gateway_approval_card_to_deny(KEY, d["request_id"], False); s.cards.append(d); s.up.set()
        gate.register_gateway_notify(KEY, card)
        try:
            args = {"path": str(F), "content": line(s.to)}
            s.block = tool_policy_block("write_file", args)
            if s.block is None: s.result = write_file_tool(**args, task_id="t")
        except BaseException as e: s.block = f"EXC {type(e).__name__}: {e}"
        finally: gate.unregister_gateway_notify(KEY); context.reset_current_session_key(k); clear_session_vars(tok); s.up.set()
def start(who="A", to="Saturday", keep=False):
    if not keep: gate.clear_session(KEY)
    F.write_text(line("Friday"), "utf-8"); read_file_tool(str(F), task_id="t")
    t = Turn(who, to); t.start(); assert t.up.wait(25), "no card"; return t
tap = lambda t, who, choice="once": gate.resolve_gateway_approval_card(KEY, choice, t.cards[0]["request_id"], actor_id=who)
waiting = lambda t: gate.has_pending_request(KEY, t.cards[0]["request_id"])
def end(t): t.join(30); assert not t.is_alive(), "stuck"; return day()
say = lambda *v: print(*v, flush=True)

if PART == "1":
    cfg();                         t = start(); r = tap(t, "B"); say("P1 default: B approves A ->", r, "| file", end(t))
    cfg(["C"]);                    t = start(); b, w, a = tap(t, "B"), waiting(t), tap(t, "A"); say("P2 [C]: B", b, "waiting", w, "A(self)", a, "| file", end(t))
    cfg(["C"], True);              t = start(); a, b, w, c = tap(t, "A"), tap(t, "B"), waiting(t), tap(t, "C"); say("P3 strict: A", a, "B", b, "waiting", w, "C", c, "| file", end(t))
    cfg(["C"], True);              t = start(); r = tap(t, "B", "deny"); say("P4 strict: B denies", r, "| file", end(t), "|", t.block[:75])
    cfg(["C"], True, timeout=2);   t = start(); f = end(t); say("P5 timeout: late C", tap(t, "C"), "| file", f, "|", t.block[:85])
    cfg(["C"], True, mode="off");  t = start(); say("P6 mode off: card", bool(t.cards)); tap(t, "C", "deny"); end(t)
if PART == "2":
    cfg(["C"], True)
    def stale(label):
        t = start(); F.write_text(line("Monday"), "utf-8"); r = tap(t, "C"); f = end(t)
        say(label, "C", r, "| file", f, "| refused by write_file:", "stale_write_blocked" in str(t.result))
    stale("P7a changed to Monday while waiting, Windows as is:")
    real = tracking.os.fstat                                                    # giả lập Linux: fstat và stat cùng ctime
    class S:
        def __init__(s, st): s.st = st
        def __getattr__(s, k): return 0 if k == "st_ctime_ns" else getattr(s.st, k)
    class OS:
        def __getattr__(s, k): return getattr(os, k)
        fstat = staticmethod(lambda fd: S(os.fstat(fd))); stat = staticmethod(lambda p, **k: S(os.stat(p, **k)))
    from tools.builtin.files import state
    tracking.os = state.os = OS()
    stale("P7b same, fstat/stat ctime made equal (Linux-like):")
if PART == "3":
    cfg(["C"], True)
    t = start(); tap(t, "C", "session"); f = end(t); t2 = start("B", keep=True); say("P8 C says session for A ->", f, "| B, same call: card", bool(t2.cards), "| file", end(t2))
    t2 = start("A", "Sunday", keep=True); say("P9 other content: card", bool(t2.cards)); tap(t2, "C", "deny"); end(t2)
    say("P11 hook fields", sorted(next(k for name, k in reversed(hooks) if name == "post_approval_response")))
    cmd = 'echo "auth-task: due Saturday" > auth-task.md'
    say("P10 same edit by terminal: policy", tool_policy_block("terminal", {"command": cmd}), "| command guard approved", gate.check_all_command_guards(cmd, "local")["approved"])
os._exit(0)
