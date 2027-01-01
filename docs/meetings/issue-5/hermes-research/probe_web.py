"""S3c qua máy chủ API của Hermes v1.1.2 (đường mà web/app riêng sẽ dùng). HTTP thật trên 127.0.0.1, ghi tệp thật.
Model được thay bằng một agent giả luôn gọi write_file qua cổng chính sách thật.
python -B probe_web.py <hermes> <deps>"""
import asyncio, json, os, pathlib, sys, tempfile
HERMES, DEPS = sys.argv[1:3]
home, work = (pathlib.Path(tempfile.mkdtemp(prefix=p)) for p in ("hermes-home-", "s3web-"))
for k in [k for k in os.environ if k.startswith(("HERMES_", "API_SERVER_"))]: del os.environ[k]
os.environ.update(HERMES_HOME=str(home), HOME=str(home), USERPROFILE=str(home), TERMINAL_CWD=str(work), HERMES_EXEC_ASK="1")
sys.path[:0] = [HERMES, DEPS]; os.chdir(work)
(home / "config.yaml").write_text(json.dumps({"approvals": {"mode": "manual", "timeout": 3,
    "approvers": ["C"], "approvers_only": True, "tools": {"write_file": "ask"}}}), "utf-8")   # chỉ C được duyệt
from unittest.mock import MagicMock
from aiohttp import web
from aiohttp.test_utils import TestClient, TestServer
from gateway.config import PlatformConfig
from gateway.platforms.api_server import APIServerAdapter
from approval.tool_policy import tool_policy_block
from tools.builtin.files.tool import write_file_tool, read_file_tool
F = work / "auth-task.md"; KEY = "test-key-0123456789"
day = lambda: F.read_text("utf-8").split()[-1]
seen = {}
def turn(**k):
    a = {"path": str(F), "content": "auth-task: due Saturday\n"}
    read_file_tool(str(F), task_id=k["task_id"]); seen["author"] = k.get("turn_author")
    seen["block"] = tool_policy_block("write_file", a)
    if seen["block"] is None: write_file_tool(**a, task_id=k["task_id"])
    return {"final_response": "done"}
agent = MagicMock(); agent.run_conversation.side_effect = turn
agent.session_prompt_tokens = agent.session_completion_tokens = agent.session_total_tokens = 0
async def main():
    ad = APIServerAdapter(PlatformConfig(enabled=True, extra={"key": KEY})); ad._create_agent = lambda *a, **k: agent
    app = web.Application(); r = app.router
    r.add_post("/v1/runs", ad._handle_runs); r.add_get("/v1/runs/{run_id}", ad._handle_get_run); r.add_post("/v1/runs/{run_id}/approval", ad._handle_run_approval)
    H = lambda who, key=KEY: {"Authorization": "Bearer " + key, "X-User-Id": who}
    async with TestClient(TestServer(app)) as c:
        async def until(rid, *want):
            for _ in range(200):
                s = await (await c.get(f"/v1/runs/{rid}", headers=H("A"))).json()
                if s.get("status") in want: return s
                await asyncio.sleep(.05)
            raise AssertionError(s)
        async def go(label, answers):
            F.write_text("auth-task: due Friday\n", "utf-8")
            x = await c.post("/v1/runs", headers=H("A"), json={"input": "Doi han sang thu Bay", "author": {"id": "A", "name": "A"}})
            rid = (await x.json())["run_id"]; card = (await until(rid, "waiting_for_approval"))["approval"]; out = []
            for who, key, body in answers:
                y = await c.post(f"/v1/runs/{rid}/approval", headers=H(who, key), json=body | {"request_id": card["request_id"]}); out.append((who, body, y.status, (await y.json()).get("resolved")))
            await until(rid, "completed", "failed"); print(label, out, "| file", day(), "|", (seen["block"] or "")[:60], flush=True); return card
        card = await go("W1 B holds the shared key:", [("B", KEY, {"choice": "once"})])
        print("   card fields", sorted(card), "| author seen by agent", seen["author"])
        await go("W2 A answers own request:", [("A", KEY, {"choice": "once"})])
        await go("W3 wrong key, then timeout:", [("B", "wrong", {"choice": "once"})])
        await go("W4 B denies:", [("B", KEY, {"choice": "deny"})])
        await go("W5 B claims to be C in the body:", [("B", KEY, {"choice": "once", "user_id": "C", "actor_id": "C"})])
asyncio.run(asyncio.wait_for(main(), 60)); sys.stdout.flush(); os._exit(0)
