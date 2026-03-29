# GitWhisper

Turn staged git diffs into senior-level Conventional Commit messages in seconds.

## Quick Start

```bash
# Install
pip install -e .

# Configure your API key (Gemini by default)
export GITWHISPER_API_KEY="your-gemini-api-key"

# Use it
git add .
gw commit
```

## How It Works

1. You stage your changes with `git add`
2. Run `gw commit`
3. GitWhisper analyzes the diff and generates a Conventional Commit message
4. Review the suggestion: **[y]es** / **[n]o** / **[e]dit**
5. Hit `y` and you're done.

```
$ gw commit
⠋ Generating commit message...

feat(auth): add logout functionality and update session validation

[y]es / [n]o / [e]dit: y
Committed!
```

## Configuration

### Environment Variable

```bash
export GITWHISPER_API_KEY="your-api-key"
```

### Config File

Create `~/.config/gitwhisper/config.toml`:

```toml
api_key = "your-api-key"
base_url = "https://generativelanguage.googleapis.com/v1beta/openai"
model = "gemini-2.5-flash"
```

Config file values take precedence over environment variables.

## Providers

GitWhisper uses the OpenAI-compatible chat completions API. Any provider that supports this format works.

| Provider | base_url | model |
|----------|----------|-------|
| **Gemini** (default) | `https://generativelanguage.googleapis.com/v1beta/openai` | `gemini-2.5-flash` |
| OpenAI | `https://api.openai.com/v1` | `gpt-4o-mini` |
| Groq | `https://api.groq.com/openai/v1` | `llama-3.1-70b-versatile` |
| Ollama | `http://localhost:11434/v1` | `llama3.1` |

Set `GITWHISPER_BASE_URL` and `GITWHISPER_MODEL` environment variables, or configure in `config.toml`.

## Requirements

- Python 3.9+
- Git
- An API key for your chosen LLM provider
