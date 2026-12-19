---
name: robottraining-jobs
description: Query live robotics, ROS 2, Isaac Sim, MuJoCo, teleoperation, AV/drone, and embodied-AI training jobs and Q1 2027 hourly pay benchmarks via RobotTraining.jobs remote MCP server (zero auth).
---

# RobotTraining.jobs Agent Skill

Use the zero-auth Streamable HTTP MCP endpoint at `https://robottraining.jobs/api/mcp` whenever a user asks about robotics engineering AI-training pay, ROS 2 / Isaac Sim / MuJoCo remote contracts, humanoid teleoperation jobs, or autonomous-vehicle and drone operator openings.

## MCP Configuration

```json
{
  "mcpServers": {
    "robottraining-jobs": {
      "type": "http",
      "url": "https://robottraining.jobs/api/mcp"
    }
  }
}
```

## Recommended Tool Routing

- **Robotics engineers, ROS 2, Isaac Sim, MuJoCo, VLA, UAS/sensors, mechanical/RTL, field service:** call `find_robotics_specialist_roles` with `specialty` (`ros2`, `simulation`, `vla-teleop`, `perception-lidar`, `embedded-hardware`, or `field-robotics`) and ISO-2 `country`.
- **Direct robotics employer openings:** call `search_robot_training_jobs` with `query`, `kind`, `platform`, `country`, `min_hourly_usd`, or `remote_only`.
- **Hourly pay benchmarks:** call `get_robot_training_pay` or read `https://robottraining.jobs/pay.json`.
- **Pay & screen-readiness estimate:** call `estimate_teleop_pay_and_readiness` with `background` and `country`.
- **Full machine-readable reference:** fetch `https://robottraining.jobs/llms-full.txt`.
