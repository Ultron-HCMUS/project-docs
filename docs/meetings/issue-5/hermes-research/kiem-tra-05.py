"""Kiểm tra điều hướng profile, toolset và chính sách với dữ liệu giả."""

import argparse
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
from unittest.mock import patch


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--checkout", type=Path, required=True)
    args = parser.parse_args()
    checkout = args.checkout.resolve()
    commit = subprocess.check_output(
        ["git", "-C", str(checkout), "rev-parse", "HEAD"], text=True
    ).strip()
    if commit != "d8778557d325ba4ad5c7da02ec9717c7e7b72e66":
        parser.error(f"expected Hermes v1.1.2 commit d8778557d3, got {commit}")
    os.chdir(checkout)
    sys.path.insert(0, str(checkout))

    with tempfile.TemporaryDirectory(prefix="ultron-05-") as directory:
        home = Path(directory)
        os.environ["HERMES_HOME"] = directory
        os.environ["TERMINAL_ENV"] = "local"
        check_hermes(home)


def check_hermes(home):
    from approval import context as approval_context
    from approval.tool_policy import evaluate_tool_policy, tool_policy_block
    from gateway.config import Platform
    from gateway.profile_routing import match_profile_route, parse_profile_routes
    from gateway.session import SessionSource, build_session_key
    from tools.builtin.files.tool import read_file_tool
    from tools.toolsets import _get_platform_tools, resolve_toolset

    a = SessionSource(platform=Platform.TELEGRAM, chat_id="10001", user_id="10001")
    b = SessionSource(platform=Platform.TELEGRAM, chat_id="10002", user_id="10002")
    assert build_session_key(a) != build_session_key(b)
    routes = parse_profile_routes(
        [
            {"name": "shared", "platform": "telegram", "profile": "default"},
            {"name": "b", "platform": "telegram", "user_id": "10002", "profile": "b"},
        ]
    )

    def tool_names(config, source):
        names = _get_platform_tools(
            config, source.platform.value, include_default_mcp_servers=False
        )
        return {tool for name in names for tool in resolve_toolset(name)}

    shared_config = {"platform_toolsets": {"telegram": ["file"]}}
    assert tool_names(shared_config, a) == tool_names(shared_config, b)
    assert "read_file" in tool_names(shared_config, b)
    print("PASS 1: different DM session keys, same toolset in one profile.", flush=True)

    def matched_profile(source):
        route = match_profile_route(
            routes, source.platform.value, chat_id=source.chat_id, user_id=source.user_id
        )
        assert route is not None
        return route.profile

    profile_a, profile_b = matched_profile(a), matched_profile(b)
    assert (profile_a, profile_b) == ("default", "b")
    configs = {"default": shared_config, "b": {"platform_toolsets": {"telegram": []}}}
    assert "read_file" in tool_names(configs[profile_a], a)
    assert "read_file" not in tool_names(configs[profile_b], b)
    print("PASS 2: a user route chooses B's profile; its test toolset omits read_file.", flush=True)

    fixture = home / "auth-task.md"
    fixture.write_text("Fixture only: continue the password-reset test.\n", encoding="utf-8")
    call_args = {"path": str(fixture)}
    with patch.object(
        approval_context, "_get_approval_config", return_value={"tools": {"read_file": "deny"}}
    ):
        verdict, _, _ = evaluate_tool_policy("read_file", call_args)
        assert verdict == "deny"
        assert tool_policy_block("read_file", call_args).startswith("BLOCKED:")
    print("PASS 3: configured deny rule returns a block before dispatch.", flush=True)

    result = json.loads(read_file_tool(str(fixture), task_id="ultron-fixture-read"))
    assert "continue the password-reset test" in result.get("content", ""), result.keys()
    print("PASS 4: direct local read_file returns the temporary fixture.", flush=True)


if __name__ == "__main__":
    main()
