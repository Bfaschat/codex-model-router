<div align="center">

<img src="assets/codex-model-router-logo.svg" alt="Codex Model Router logo" width="140">

<h1>Codex Model Router</h1>

<p><strong>A deliberate routing workflow for Codex.</strong><br>
Send each task to the right specialist, with the reasoning effort it deserves.</p>

<p>
  <img src="https://img.shields.io/badge/Codex-native%20subagents-7764c2?style=flat-square" alt="Native Codex subagents">
  <img src="https://img.shields.io/badge/Models-Sol%20%2B%20Astra-247d6d?style=flat-square" alt="Sol and Astra">
  <img src="https://img.shields.io/badge/Reasoning-4%20levels-5468bd?style=flat-square" alt="Four reasoning levels">
  <img src="https://img.shields.io/badge/Status-initial%20release-697386?style=flat-square" alt="Initial release">
</p>
<p>
  <a href="https://github.com/Bfaschat/codex-model-router/stargazers"><img src="https://img.shields.io/github/stars/Bfaschat/codex-model-router?style=flat-square&amp;logo=github&amp;color=7764c2" alt="Stars"></a>
  <a href="https://github.com/Bfaschat/codex-model-router/forks"><img src="https://img.shields.io/github/forks/Bfaschat/codex-model-router?style=flat-square&amp;color=7764c2" alt="Forks"></a>
  <a href="https://github.com/Bfaschat/codex-model-router/issues"><img src="https://img.shields.io/github/issues/Bfaschat/codex-model-router?style=flat-square&amp;color=7764c2" alt="Open issues"></a>
  <a href="https://github.com/Bfaschat/codex-model-router/pulls"><img src="https://img.shields.io/github/issues-pr/Bfaschat/codex-model-router?style=flat-square&amp;color=7764c2" alt="Open pull requests"></a>
  <a href="https://github.com/Bfaschat/codex-model-router/commits/main"><img src="https://img.shields.io/github/last-commit/Bfaschat/codex-model-router?style=flat-square&amp;color=7764c2" alt="Last commit"></a>
  <a href="https://github.com/Bfaschat/codex-model-router/graphs/contributors"><img src="https://img.shields.io/github/contributors/Bfaschat/codex-model-router?style=flat-square&amp;color=7764c2" alt="Contributors"></a>
</p>

[How it works](#how-it-works) · [The team](#the-team) · [Effort routing](#effort-routing) · [Getting started](#getting-started)

</div>

> **Validation:** Skill metadata, all eight presets and the installer have passed package checks. A native ChatGPT smoke test also passed **25/25** independent checkout validation cases. [See the test evidence](#verified-chat-smoke-test). The chat test is not a Codex runtime test; live Codex delegation remains untested.

## A better way to use a team

A file rename does not need the same reasoning as a security audit. A UI task should not drag an entire backend investigation into its context.

Codex Model Router is designed to keep that distinction clear. It pairs task-specific briefs with native Codex agents, uses the lightest suitable reasoning setting, and brings the relevant findings back to the main conversation. Complex work gets more thought; simple work stays simple.

## How it works

<img src="assets/routing.gif" alt="Animated example: a checkout task reaches the supervisor, is routed to a developer, security analyst and senior QA specialist, and their findings return for review." width="100%">

1. **Assess.** Identify the task, risk, dependencies and required evidence.
2. **Route.** Select the specialist and reasoning level. Keep straightforward work local when delegation adds no value.
3. **Execute.** Send a compact brief, the relevant files and acceptance criteria. Run only independent tasks in parallel.
4. **Reconcile.** Check the evidence, resolve conflicts, and return the finished result with a concise routing log.

### Before and after

| Without a routing policy | With Codex Model Router |
| :--- | :--- |
| One default model and effort for every job | A model and effort matched to the job |
| Broad, repeated context in each request | Small, task-specific briefs |
| Several workers editing the same file | Explicit ownership and dependency order |
| Expensive retries without explanation | Escalations with a recorded reason |
| Hard-to-audit delegation | Requested settings and observed outcomes |

The goal is to avoid unnecessary work, not promise a fixed percentage of token savings. Delegating a small task can actually cost more than completing it directly.

## The team

<img src="assets/specialists.gif" alt="Eight specialist routes across GPT-6.2 Sol and Astra at low, medium, high and extra-high effort." width="100%">

| Specialist | Model | Effort | Typical assignment |
| :--- | :--- | :--- | :--- |
| Quick operator | GPT-6.2 Sol | Low | Small changes, file names, simple questions |
| Developer | GPT-6.2 Sol | Medium | Features, routine fixes, implementation |
| UI/UX designer | GPT-6.2 Sol | High | Layout, interactions, accessibility |
| Senior developer & QA | GPT-6.2 Sol | Extra high | Difficult bugs, regression checks |
| Idea brainstormer | GPT-6.2 Astra | Low | Explore options and starting points |
| Research analyst | GPT-6.2 Astra | Medium | Research, comparison, evidence |
| Security analyst | GPT-6.2 Astra | High | Defensive code review and risk analysis |
| Supervisor & architect | GPT-6.2 Astra | Extra high | Complex planning, dependency coordination, final review |

The supervisor owns the plan for complex jobs. The main Codex agent coordinates dispatch and result collection; a supervisor is not an always-on background service.

These are included native custom-agent presets. Model and effort availability depends on the user's Codex client and account; unsupported routes should be reported rather than silently substituted.

## Effort routing

<img src="assets/escalation.gif" alt="Animated example of a medium effort task escalating to a high effort security review when evidence is missing, then reporting the selected route and outcome." width="100%">

Use **low** for mechanical work, **medium** for ordinary implementation, **high** for demanding decisions, and **extra high** when the complexity justifies it.

A blocked worker should return a specific missing fact, a failed check, or a dependency. The coordinator can retry a small bounded task, select a stronger route, or ask for a decision if one is truly needed. Merely encountering a blocker is not a reason to send a whole repository to a more expensive model.

### A model request you can audit

Every delegated task should leave a short record:

```text
Illustrative routing log (not a recorded test run)

TASK            REQUESTED MODEL   EFFORT    OUTCOME
checkout fix    gpt-6.2-sol       medium    completed
access review   gpt-6.2-astra     high      findings returned
regression QA   gpt-6.2-sol       xhigh     tests checked
```

The log records the requested configuration, reported execution status, checks and any fallback. It does not claim independent backend model verification unless the runtime supplies it.

## What belongs in a brief?

A task brief should be short enough to review and precise enough to execute:

```text
Goal:        Correct checkout validation.
Scope:       Checkout form and its tests.
Constraints: Preserve the API contract.
Deliver:     Patch, verification commands, unresolved risks.
```

Keep shared files under one writer at a time. A security reviewer or research analyst can work read-only while implementation proceeds elsewhere. The main agent checks the final changes before handing them back.

## Getting started

The package includes a standalone skill, eight native custom-agent definitions, and an installer that preserves existing files. It does not change your global model, permissions, or provider.

**Requirements:** Git, Python 3.11+ (for the validation tests), and a Codex client/account supporting custom agents and the selected models.

Clone the repository:

```bash
git clone https://github.com/Bfaschat/codex-model-router.git
cd codex-model-router
```

Install for one project (replace the example path with your project directory):

```bash
python3 install.py --project /path/to/project --dry-run
python3 install.py --project /path/to/project
```

Or install for your user account:

```bash
python3 install.py --user --dry-run
python3 install.py --user
```

The installer places the skill under `.agents/skills/codex-model-router/` and the eight agent definitions under `.codex/agents/` in the selected project or home directory. It refuses to overwrite a different file. Restart Codex if the new skill or agents do not appear.

Open the target project in Codex and invoke the skill:

```text
$codex-model-router Fix checkout validation, independently review
access checks, and run the relevant regression tests.
```

For a direct check of the package, run:

```bash
python3 -m unittest discover -s tests -v
```

If a model or reasoning level is not available, the router should report it rather than silently switching. Check the actual subagent configuration and results in Codex's agent UI. The skill cannot guarantee token savings or change the running main model.

Read the official [Codex subagent configuration](https://learn.chatgpt.com/docs/agent-configuration/subagents) and [skill authoring guide](https://learn.chatgpt.com/docs/build-skills) for the underlying capabilities.

## Verified chat smoke test

**24 December 2026 · 25/25 checks passed.** The published routing policy and specialist briefs were applied to native ChatGPT subagents, without opening Codex. The task was a small Python checkout total function, with strict integer-cent inputs and quantity limits.

| Routed task | Requested model | Effort | Observed result |
| :--- | :--- | :--- | :--- |
| Developer: implement checkout validation | `gpt-6.2-sol` | Medium | Returned the function |
| Security analyst: independently design validation checks | `gpt-6.2-astra` | High | Returned 25 checks |
| Coordinator: execute the returned function and checks | Main session | Not exposed | 7 valid totals and 18 invalid pairs passed |

The two independent native agent requests returned successfully, with no fallback. The main session ran the returned code against the independent verification cases. The checks covered inclusive bounds, exact integer types, boolean and subclass rejection, and required `ValueError` behavior.

Reproduce the code-level result locally:

```bash
python3 examples/chat_smoke_test.py
# PASS: 7 valid totals, 18 rejected pairs
```

The fixture reproduces the implementation and checks, not the original model dispatches. This verifies a two-role routing smoke test in ChatGPT, not installation or live dispatch of the Codex custom-agent TOML files. The requested model IDs and efforts were accepted; backend identity and token savings were not independently measured. The other six routes have not been live-tested in this run.

## Contributing

Pull requests and issue reports are welcome.

Useful contributions include stronger routing rubrics, compact task briefs, model compatibility reports, and reproducible test cases. Changes to the routing policy should explain why a route is better suited to the workload.

A meaningful benchmark compares the same tasks and environment, reports token usage and completion quality, and includes the coordination cost. Claims should follow the measurements.

### Contributors

<a href="https://github.com/Bfaschat/codex-model-router/graphs/contributors"><img src="https://contrib.rocks/image?repo=Bfaschat/codex-model-router" alt="Project contributors"></a>

---

<div align="center">

<strong>Codex Model Router</strong><br>
A project by <a href="https://github.com/Bfaschat">Bfaschat</a>.

</div>
