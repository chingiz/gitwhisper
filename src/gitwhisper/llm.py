from __future__ import annotations

import httpx

from gitwhisper.config import Config

SYSTEM_PROMPT = """\
You are a git commit message generator. Analyze the provided diff and generate \
a single commit message following the Conventional Commits specification.

Format: type(scope): description

Types: feat, fix, docs, style, refactor, perf, test, build, ci, chore
- scope is optional but recommended (infer from file paths)
- description must be lowercase, imperative mood, no period at end
- Keep under 72 characters
- If the diff includes multiple concerns, focus on the primary change

Respond with ONLY the commit message. No explanation, no quotes, no markdown."""


def generate_commit_message(diff: str, config: Config) -> str:
    response = httpx.post(
        f"{config.base_url}/chat/completions",
        headers={
            "Authorization": f"Bearer {config.api_key}",
            "Content-Type": "application/json",
        },
        json={
            "model": config.model,
            "messages": [
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": f"Generate a commit message for this diff:\n\n{diff}"},
            ],
            "temperature": 0.3,
            "max_tokens": 200,
        },
        timeout=30.0,
    )
    response.raise_for_status()
    data = response.json()
    return data["choices"][0]["message"]["content"].strip()
