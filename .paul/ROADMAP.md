# Roadmap: GitWhisper

## Overview

GitWhisper goes from zero to a demo-ready CLI tool that turns staged git diffs into polished Conventional Commit messages via LLM, with an interactive review flow and terminal polish.

## Current Milestone

**v0.1 Initial Release** (v0.1.0)
Status: Complete
Phases: 4 of 4 complete

## Phases

| Phase | Name | Plans | Status | Completed |
|-------|------|-------|--------|-----------|
| 1 | Plumbing | 1 | Complete | 2026-03-29 |
| 2 | The Brain | 1 | Complete | 2026-03-29 |
| 3 | The Loop | 1 | Complete | 2026-03-29 |
| 4 | Polish | 1 | Complete | 2026-03-29 |

## Phase Details

### Phase 1: Plumbing

**Goal:** Working CLI skeleton that captures staged git diffs
**Depends on:** Nothing (first phase)
**Research:** Unlikely (standard Python CLI patterns)

**Scope:**
- Python project scaffolding (pyproject.toml, src layout)
- CLI entry point via Typer with `gw commit` command
- `git diff --cached` execution and output capture
- Error handling for no staged changes

**Plans:**
- [x] 01-01: Project setup + CLI + diff capture

### Phase 2: The Brain

**Goal:** LLM integration that generates Conventional Commit messages from diffs
**Depends on:** Phase 1 (needs diff output to send to LLM)
**Research:** Unlikely (standard API call patterns)

**Scope:**
- LLM API client (OpenAI-compatible)
- System prompt for Conventional Commits formatting
- Diff-to-message pipeline
- Config file for API key and model settings

**Plans:**
- [x] 02-01: LLM integration + config + system prompt

### Phase 3: The Loop

**Goal:** Interactive review flow: display message, prompt y/n/e, execute commit
**Depends on:** Phase 2 (needs generated commit message)
**Research:** Unlikely (standard CLI interaction)

**Scope:**
- Display generated commit message in terminal
- Interactive prompt: [y]es / [n]o / [e]dit
- Execute `git commit -m "..."` on confirmation
- Edit flow: open message in editor or inline edit

**Plans:**
- [x] 03-01: Interactive review + commit execution

### Phase 4: Polish

**Goal:** Demo-ready UX with spinner and color-coded output
**Depends on:** Phase 3 (needs working end-to-end flow)
**Research:** Unlikely (Rich library patterns)

**Scope:**
- Loading spinner during LLM API call
- Color-coded feat/fix/docs/refactor tags
- Clean terminal output formatting
- README with usage instructions

**Plans:**
- [x] 04-01: Spinner + colors + README

---
*Roadmap created: 2026-03-29*
*Last updated: 2026-03-29 — v0.1 Milestone complete*
