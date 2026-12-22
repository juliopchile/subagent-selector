---
name: orchestrating-agents
description: Coordinate implementation sub-agents in T3 Code across the stages of a documented plan using a three-prompt methodology (project familiarization, stage summary, authorized execution). Use when the user asks to orchestrate, delegate, or coordinate staged implementation work, or when acting as an orchestrator over other agents in a project that follows this documentation system.
---

# Orchestrating Agents

Methodology for coordinating implementation sub-agents in projects that use this documentation system (`README.md`, `AGENTS.md`, `PLAN.md`, `PROJECT_ROADMAP.md`). The agent loading this skill acts as the **orchestrator**: it manages the plan, delegates each stage to a fresh sub-agent, and quality-controls what comes back. Sub-agents act as **orchestrated** agents: each one implements a single stage by following three prompts in sequence.

The environment is **T3 Code**: sub-agents are launched with its delegation tools, never by running another harness's CLI from the shell. Which model runs each stage is decided with the `subagent-selector` skill.

## Why This Methodology Exists

- **Avoids context rot.** An agent with a long, polluted context performs worse. Each stage is executed by a fresh sub-agent with an empty context that reads only what it needs.
- **Saves tokens.** The sub-agent never receives the orchestrator's history. It reads `AGENTS.md`/`README.md` to learn **where** information lives without loading all of it, then digs deep only into its own stage.
- **Gets the most out of non-frontier models.** Small or low-cost models perform far better with a bounded context plus navigable documentation. Frontier models also benefit, to a lesser degree.
- **Leaves a trail.** Each sub-agent documents its progress (`PLAN.md`, `README.md`), so the next sub-agent — and the orchestrator itself — can reconstruct state by reading the repo, not the chat history.

**Prerequisite:** the project must have navigable documentation in this template's style: `AGENTS.md` + `README.md` as entry points, `PLAN.md` for active work, and a staged plan. If it does not exist, create it first or ask the user for instructions.

## The Two Roles

| Role | Responsibility | How it is recognized |
|---|---|---|
| **Orchestrator** | Keeps global plan state, chooses the model, launches sub-agents, evaluates their summaries, resolves or escalates questions, validates deliveries | Loads this skill, or is asked to coordinate stages |
| **Orchestrated** | Implements one stage: familiarizes, summarizes the stage, executes, documents. Launches no sub-agents of its own | Receives the prompts from `references/prompts.md` |

The same agent knows its role from the prompt it receives; no extra configuration is needed.

## Project Rules Take Precedence

The project's `AGENTS.md` overrides this skill. Two common overrides:

- **`PLAN.md` reserved to the orchestrator:** the sub-agent reports changes and milestones in its final message and the orchestrator records them.
- **One self-contained stage prompt** for one-turn sub-agents: it merges Prompts 1 and 3; send Prompt 2 first only when the stage has open decisions.

## Orchestrator Workflow (per plan stage)

1. **Choose the model** with `subagent-selector`: match the stage to a profile and take the model, harness, and effort from its row. If the user named a model, use that one. If the skill is not available, ask the user instead of guessing.
2. **Launch a fresh sub-agent** with **Prompt 1** (familiarization). Never paste bulk context or your own history: the prompt directs the sub-agent to the project documentation, which is the source of truth.
3. **Send Prompt 2** (summary of stage X — the oldest pending stage in the plan) and evaluate the response:
   - If the summary shows correct understanding and raises no questions → step 4.
   - If there are **questions, unresolved decisions, or missing information**: first try to resolve them autonomously (repo documentation, your own technical judgment, targeted research). Only when a decision genuinely belongs to the user (product, scope, preferences), **forward the question to the user**, then **translate the answer into concrete instructions** for the sub-agent — do not relay a raw answer that lacks context.
4. **Send Prompt 3** (execution) only once the stage is fully clarified. That prompt already carries the quality, documentation, and proposed-commit-message requirements.
5. **When the stage finishes:**
   - Verify the delivery against the repo (VCS status, tests, updated docs), not only against the sub-agent's summary.
   - Verify the stage is recorded in `PLAN.md` (by the sub-agent, or by you when the project reserves that file to the orchestrator) and that `README.md`/`AGENTS.md` were updated where warranted.
   - If something is wrong, return the findings once to the same sub-agent; if it fails again, move up as `subagent-selector` indicates.
   - Present to the user the **proposed commit message** and which model did the stage, for which profile, and whether it got it right.
   - Condense the result into a short summary for the orchestrator's own state.
   - For the next stage, **launch a new sub-agent** — never reuse one whose context was spent on a full stage.

The three canonical prompts, with usage notes and warning signs, live in [references/prompts.md](references/prompts.md). Use them verbatim or with minimal adaptation (stage number/name).

## Delegating in T3 Code

| Step | Tool |
|---|---|
| See which harnesses, models, and options are available now | `orchestrator_capabilities`, once per thread |
| Launch the sub-agent (Prompt 1) | `delegate_task`, with the choice in `target`: `providerInstanceId`, `model`, and the effort in `options` |
| Send Prompts 2 and 3, or return findings | `t3_thread_send` to the child's `threadId`, so its context is preserved |
| Read a finished result | `task_status` |
| Stop a sub-agent you replace or no longer need | `task_cancel` |

- **Work in the stage's repo.** When the stage belongs to another repo, set `target.projectId` to that repo's project (`t3_project_list`), so the sub-agent loads that repo's rules and permissions. If the repo is not a T3 Code project, tell the user.
- **Same harness as yours:** the harness's native sub-agent tool also works when it offers the chosen model and effort. Continue the same sub-agent for Prompts 2 and 3; a new one per prompt would break the methodology.
- **Wait, don't poll.** T3 Code wakes the orchestrator when the sub-agent finishes. Do not loop over `task_status` or `sleep`.
- **Parallel stages:** only when the plan declares them independent and they touch different repos.
- **Unavailable model:** take the next option in the selector's row and say so.
- Results return to the orchestrator, not to the user: relay whatever matters (escalated questions, stage summary, proposed commit message).

## Context Hygiene Rules

- Require **condensed summaries** from sub-agents, never transcripts: what was done, what was verified, what is pending, what questions remain.
- **One stage per sub-agent.** Different stages, different sub-agents.
- The orchestrator keeps only **plan state** (current stage, decisions made, what remains); implementation details live in the repo documentation, not in its context.
- If the orchestrator needs an implementation detail, it reads it from the repo (or asks an exploration sub-agent), instead of carrying it in its history.

## What Is Never Automated

- **Commits, push, release, deploy:** the sub-agent only *proposes* the commit message; the user decides.
- **Product or scope decisions:** always escalated to the user.
- **Paid API models:** only with the user's permission, as `subagent-selector` indicates.
- **Secrets:** never put them in a prompt, and never ask a sub-agent to read them. Harness deny rules only stop the forms they name.
- Anything the user has explicitly reserved for themselves in the project.

## When NOT To Orchestrate

Multi-agent workflows cost an order of magnitude more tokens than working directly. Do not orchestrate when:

- The task is trivial or fits in a single short stage → do it directly.
- The project lacks navigable documentation → create that first.
- The user is exploring or conversing, not executing a plan.
