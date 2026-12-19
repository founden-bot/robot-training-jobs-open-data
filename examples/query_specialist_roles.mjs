#!/usr/bin/env node
// Query live robotics specialist roles from RobotTraining.jobs MCP v1.1.0 (Node 18+, zero deps).
const specialty = process.argv[2] || "ros2";

const res = await fetch("https://robottraining.jobs/api/mcp", {
  method: "POST",
  headers: {
    "Content-Type": "application/json",
    Accept: "application/json, text/event-stream",
    "User-Agent": "robot-training-jobs-example/1.1.0",
  },
  body: JSON.stringify({
    jsonrpc: "2.0",
    id: 1,
    method: "tools/call",
    params: {
      name: "find_robotics_specialist_roles",
      arguments: { specialty, remote_only: false, limit: 8 },
    },
  }),
});

if (!res.ok) {
  throw new Error(`HTTP ${res.status}: ${await res.text()}`);
}
const data = await res.json();
console.log(JSON.stringify(data, null, 2));
