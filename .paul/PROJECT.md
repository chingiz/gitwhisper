# GitWhisper

## What This Is

A lightweight CLI tool that analyzes staged git diffs using an LLM and generates structured Conventional Commit messages with an interactive review flow. Developers run a single command after staging changes, and GitWhisper produces a senior-level commit message categorized as feat, fix, docs, refactor, chore, etc.

## Core Value

Developers can maintain high-quality, structured git histories without the cognitive overhead of manually summarizing complex diffs.

## Current State

| Attribute | Value |
|-----------|-------|
| Version | 0.1.0 |
| Status | Prototype |
| Last Updated | 2026-03-29 |

## Requirements

### Validated (Shipped)

- [x] Automatic diff extraction via `git diff --cached` — Phase 1

### Active (In Progress)

- [ ] Context-aware AI summarization via LLM API
- [ ] Conventional Commit formatting (feat, fix, docs, refactor, chore, etc.)
- [ ] Interactive review: display message, prompt [y/n/e] (Yes/No/Edit)

### Planned (Next)

- [ ] Loading spinner during AI call
- [ ] Color-coded feat/fix tags in terminal output
- [ ] Configuration file for API key and commit style preferences

### Out of Scope

- GUI or web interface — CLI only for v1.0
- Multi-language LLM output — English only
- Unstaged changes analysis — staged only (`--cached`)

## Target Users

**Primary:** Senior developers and architects
- Care about clean, searchable, standardized git logs
- Use Conventional Commits
- Want automated consistency across team repos

**Secondary:** Founders and solo developers
- Need to ship fast
- Want professional repo history for scaling or audits

## Context

**Business Context:**
Built as a developer productivity tool. The "magic moment" is: stage changes, run `gw commit`, review a perfect commit message, hit Enter.

**Technical Context:**
- CLI tool: Python 3.9+ with Typer
- LLM API integration (Groq, OpenAI GPT-4o-mini, or local Ollama)
- Simple config via `.env` or config file

## Constraints

### Technical Constraints
- Must work as a standalone CLI tool
- Must support at least one LLM provider at launch
- Must parse `git diff --cached` output reliably

### Business Constraints
- MVP target: ~3.5 hours of development time
- Must be demo-ready with a compelling example

## Key Decisions

| Decision | Rationale | Date | Status |
|----------|-----------|------|--------|
| CLI-only interface | Fastest path to MVP; matches developer workflow | 2026-03-29 | Active |
| Conventional Commits format | Industry standard; searchable and automatable | 2026-03-29 | Active |
| Python + Typer | Developer familiarity; rich CLI features built-in | 2026-03-29 | Active |
| Python >=3.9 | System Python is 3.9.6; future annotations for type hints | 2026-03-29 | Active |

## Success Metrics

| Metric | Target | Current | Status |
|--------|--------|---------|--------|
| Diff to commit message | < 5 seconds | - | Not started |
| Commit format accuracy | Correct Conventional Commit syntax | - | Not started |
| Interactive flow | y/n/e works reliably | - | Not started |

---
*PROJECT.md — Updated when requirements or context change*
*Last updated: 2026-03-29 after Phase 1*
