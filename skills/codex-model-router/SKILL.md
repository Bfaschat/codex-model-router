---
name: codex-model-router
description: Route independent Codex tasks to specialist agents with appropriate models and reasoning effort. Use for multi-step coding, reviews, debugging, research, design, or explicit requests to control subagent model or effort. Keep small tasks local.
---

# Codex Model Router

Use native Codex subagents, not a separate provider or custom API client. The main agent owns execution, permissions, and final verification. This skill does not change the main session's model, enable unavailable features, or expand permissions.

## Decide whether to delegate

Keep simple or tightly coupled work in the main session. Extra agents consume context, time, and coordination tokens. For complex independent work, define bounded tasks, the permitted write scope, dependencies, and the evidence needed to finish. Use the Supervisor for genuinely complex planning and review, not every request.

## Select a native route

The companion custom agent files define eight default routes. Confirm that the agent names, model and effort are available in the current Codex client/account. Invoke the named native agent with its task brief; do not merely tell a worker in prose to change its model.

| Agent name | Model | Effort | Use |
|---|---|---|---|
| router_quick_operator | gpt-6.2-sol | low | Mechanical changes or small independent checks |
| router_developer | gpt-6.2-sol | medium | Routine implementation and unit tests |
| router_ui_designer | gpt-6.2-sol | high | UI, UX, responsiveness, accessibility |
| router_senior_qa | gpt-6.2-sol | xhigh | Difficult debugging, performance, regression tests |
| router_brainstormer | gpt-6.2-astra | low | Distinct options for a bounded question |
| router_research_analyst | gpt-6.2-astra | medium | Source-backed research and comparisons |
| router_security_analyst | gpt-6.2-astra | high | Authorized defensive security and privacy review |
| router_supervisor | gpt-6.2-astra | xhigh | Architecture, dependencies, planning and final synthesis |

Default to the least demanding suitable route. Low is for trivial work; medium for ordinary work; high for difficult decisions; xhigh for exceptionally difficult work. Models and effort levels must be supported by the account and client. Do not invent availability. If a preset fails, report the rejection and use a compatible route only within the user's constraints.

Respect explicit model and effort selections. A named custom agent's configured model and effort take precedence over spawn overrides in supported Codex versions. For a different explicit combination, use a native generic agent with explicit supported model and effort settings, adding the specialist instructions to the brief; if native overrides are unavailable, explain the limitation rather than pretending to apply the setting. Do not change persisted agent configs unless asked.

## Dispatch

1. Determine whether independent work exists. For complex architecture, request a short plan from the supervisor; the main agent validates and schedules that plan.
2. For each task specify the goal, necessary files/context, constraints, permitted files to edit, acceptance checks and expected result. Pass only relevant context; do not replay a long conversation when a compact brief suffices.
3. Run independent tasks in parallel within the available agent capacity. Assign one writer per file or branch; schedule dependencies in order. For read-only review, state that restriction explicitly. Do not recursively delegate from specialist agents.
4. Collect results, inspect changes and run the necessary verification. The main agent owns the final answer. Ask a worker for a sharper bounded retry if needed, and escalate only when evidence or risk justifies it.

If native agents are unavailable, continue directly when appropriate and report that no delegation occurred. Never launch another Codex CLI process, use a different provider, or request credentials to force routing.

For an explicitly requested test outside Codex, use only that host's supported native agent and model/effort controls if available, applying the equivalent specialist briefs. Run a synthetic bounded task with independently designed checks. Record requested settings, returned results and actual verification, and distinguish the host-specific routing test from a Codex runtime test. Do not launch Codex just to test the workflow or claim all eight routes were tested from a partial test.

## Report

For each delegated task, return a brief routing log with the task, assigned specialist, exact requested model ID, requested reasoning effort, observed outcome and relevant checks. Record rejected or changed routes. Do not claim an independently verified backend model identity unless the runtime exposes it; a successful dispatch proves only the accepted request and returned result. If working directly, say so. Do not invent token counts, pricing, savings or benchmark results.

Example brief: "Fix input validation in src/checkout.ts; preserve API shape; edit only that file and its tests. Return the patch, actual test results and any blocked checks."
