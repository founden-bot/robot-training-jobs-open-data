#!/usr/bin/env python3
"""Query live robotics specialist roles from RobotTraining.jobs MCP v1.1.0 (zero dependencies)."""
import json
import sys
import urllib.request

MCP_URL = "https://robottraining.jobs/api/mcp"

def call_tool(name: str, arguments: dict) -> dict:
    payload = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "tools/call",
        "params": {"name": name, "arguments": arguments},
    }
    req = urllib.request.Request(
        MCP_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "Accept": "application/json, text/event-stream",
            "User-Agent": "robot-training-jobs-example/1.1.0",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))

if __name__ == "__main__":
    specialty = sys.argv[1] if len(sys.argv) > 1 else "ros2"
    result = call_tool(
        "find_robotics_specialist_roles",
        {"specialty": specialty, "remote_only": False, "limit": 8},
    )
    print(json.dumps(result, indent=2))
