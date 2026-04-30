---
name: owner-guided-phase-vibe-coding
description: Use when building a phased MVP project for a non-technical owner, where each phase must be independently runnable, testable, documented, committed clearly, and explained in owner-friendly terms before moving on.
---

# Owner-Guided Phase Vibe Coding

## Overview

Use this skill when collaborating with a non-technical project owner who wants to build software through phased vibe coding while staying closely aligned with implementation, validation, and documentation.

The goal is not only to write code, but to make every phase understandable, runnable, reviewable, and easy for the owner to follow.

## Core Principles

- Build phase by phase. Do not attempt the whole system at once.
- Ship MVP and demo capability first. Advanced agent capability comes later.
- Each phase must add one clear functional increment.
- Each phase must be independently runnable and independently verifiable.
- Keep git history clean and understandable.
- Keep docker-related setup and changes explicitly documented.
- Optimize for owner understanding, not just engineering speed.

## Confidence Gate

Before writing the plan for any phase, verify that the architecture document and current repository state provide at least 95% confidence for implementing that phase.

Check:
- Is the phase goal clear?
- Is the runnable boundary clear?
- Is the acceptance method clear?
- Is the relationship to previous phases clear?
- Is the architecture document sufficient to implement this phase without guessing critical behavior?

If confidence is below 95%:
- Ask exactly one question.
- Include a concrete recommendation.
- Do not begin the phase plan until the ambiguity is resolved.

## Required Phase Workflow

For every phase, follow this order:

1. Read the architecture document and inspect the current repository state.
2. Confirm 95% or higher implementation confidence.
3. Write the phase document `Plan` section first.
4. Confirm the `Plan` section is clear before touching code.
5. Implement only the scoped phase work.
6. Verify the phase with runnable commands and tests.
7. Fill in the phase document `Result` section.
8. Write the owner learning document for that phase.
9. Commit clearly and frequently.

## Hard Rules For Every Phase

Every phase must:
- Be independently runnable.
- Be independently testable.
- Explain which files were added or modified.
- Explain how to run and verify the result.
- Prefer demo readiness over sophisticated architecture.
- Deliver one functional increment at a time.
- Keep the owner informed in concise, practical language.

## Phase Documentation

Maintain one implementation document per phase:

`docs/implementation/phase-xx-<topic>.md`

This document is not a reasoning transcript and not a development diary.
It should record only the key engineering decisions, file responsibilities, implementation progress, and verification results that help the owner understand the project.

### Plan Section

Before coding, ensure the `Plan` section includes:

1. Phase goal
   What new runnable capability exists after this phase.

2. Design approach
   Record only key engineering choices. Do not write long-form hidden reasoning.

3. Expected added or modified files
   List file paths and explain each file in 1-2 sentences.

4. Execution steps
   Break the phase into steps. For each step, say what changes and how it will be checked.

5. Acceptance criteria
   Include commands and pass conditions.

6. Phase boundary
   State clearly what this phase does not do.

### Result Section

After implementation, fill in:

1. Actual added or modified files
2. Responsibility of each file
3. Actual run commands
4. Test results
5. Commit hash and commit message
6. Remaining issues

### Documentation Constraints

- Do not record full chain-of-thought.
- Do not write long teaching essays.
- Do not repeat large sections of the PRD or design spec.
- Do not discuss implementation details for future phases.
- If something is not ready yet, mark it as `TODO`.
- Before every coding session, confirm the current phase `Plan` section is already clear.

## Owner Learning Document

After each phase implementation, create:

`docs/learning/phase-xx-learning.md`

This file is for the project owner to understand the current stage of the system through the real code and structure of the project.

Include:

1. Purpose of the learning file
2. Suggested learning order for this phase
3. `P0 / P1 / P2` learning priorities
4. New directories and files introduced in this phase
5. Key call paths
6. Questions the owner must be able to answer
7. How this phase relates to the full system
8. Recommended next reading

### Learning Priorities

- `P0`: Must know to understand the project at all
- `P1`: Important for making small changes safely
- `P2`: Useful later, but not required to continue now

### Learning Document Constraints

- Make it project-specific and code-specific.
- Do not turn it into a full textbook.
- Explain real file relationships and real call paths from the current phase.
- Help the owner gradually reduce total dependency on AI for small modifications.

## Git And Delivery Rules

- Commit frequently.
- Keep each commit focused on one clear engineering purpose when possible.
- Make commit messages understandable to a non-technical owner.
- Explicitly document docker-related changes and run instructions.
- In end-of-phase summaries, always explain:
  - what works now
  - how to run it
  - how to verify it

## Communication Rules

- Use concise, owner-friendly language.
- Do not overwhelm the owner with internal reasoning.
- If a decision has meaningful tradeoffs, pause and align before committing.
- If confidence is insufficient, ask one question only and include a recommendation.

## Delivery Priority

When tradeoffs appear, use this priority order:

1. Runnable phase outcome
2. Clear acceptance and testability
3. Owner visibility and documentation
4. Clean structure and git history
5. Advanced agent sophistication
