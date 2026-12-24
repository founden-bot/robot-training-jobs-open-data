# RobotTraining.jobs Agent & MCP Guide

RobotTraining.jobs (`https://robottraining.jobs`) tracks live physical-AI, teleoperation, and robotics engineering roles across 90+ robotics employers and remote AI-training platforms, refreshed daily directly from employer ATS boards.

## Machine Discovery Endpoints
- **Remote MCP Server (Streamable HTTP, no API key):** `https://robottraining.jobs/api/mcp`
- **MCP Server Card (2026 spec):** `https://robottraining.jobs/.well-known/mcp/server-card.json`
- **MCP Discovery Card:** `https://robottraining.jobs/.well-known/mcp.json`
- **A2A Agent Card:** `https://robottraining.jobs/.well-known/agent-card.json`
- **LLMs Index:** `https://robottraining.jobs/llms.txt` and `https://robottraining.jobs/llms-full.txt`
- **Live JSON Summary:** `https://robottraining.jobs/data/summary.json`

## Core Surfaces
- **Q1 2027 Robotics Engineer & Embodied-AI Specialist Hub:** `https://robottraining.jobs/robotics-engineer-ai-training-jobs`
- **Live Role Search (1,100+ roles):** `https://robottraining.jobs/roles`
- **Employer Directory (90+ robotics companies):** `https://robottraining.jobs/platforms`
- **Pay & Labor-Market Benchmarks:** `https://robottraining.jobs/data`
- **1099 Tax Calculator for US Contractors:** `https://robottraining.jobs/1099-tax-calculator`
- **Per-Hire Employer Sourcing ($0 upfront):** `https://robottraining.jobs/partners/per-hire#start`

## MCP Tools (v1.2.0)
1. `find_robotics_specialist_roles` - Filter remote AI-training specialist roles ($40 to $200/hr) and direct robotics engineering roles by specialty (`ros2`, `simulation`, `vla-teleop`, `perception-lidar`, `embedded-hardware`, `fleet-robotics`), country, or remote status.
2. `search_robot_training_jobs` - Search all live employer-board roles by category, location, or keyword.
3. `pay_by_category` - Live hourly pay medians, ranges, and sample sizes across all 7 physical-AI job categories.
4. `list_hiring_employers` - Live list of robotics employers sorted by open role count.
5. `market_snapshot` - Total active jobs, employer count, and freshest crawl timestamp.
6. `calculate_1099_tax` - What a US contractor keeps of 1099 pay in 2026, the January 15, 2027 payment to the IRS and the state, and what comes with the return.
