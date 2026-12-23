# Claude Code — Free LLM API Config

Claude Code speaks the **Anthropic Messages API** (`/v1/messages`), not OpenAI Chat Completions (`/v1/chat/completions`). Setting `ANTHROPIC_BASE_URL` directly to an OpenAI-only `/v1` endpoint will fail.

## Option 1: One-Click Local Protocol Bridge (Recommended)

Use **<a href="https://openlapwing.org" target="_blank" rel="noopener">OpenLapwing</a>** (<a href="https://github.com/open-free-llm-api/openlapwing" target="_blank" rel="noopener">GitHub</a>) to translate Anthropic Messages ↔ OpenAI Chat / Gemini Native locally on `http://127.0.0.1:8399` with automatic `429` failover across your free API keys (Gemini, Groq, NVIDIA NIM, OpenRouter, etc.).

## Option 2: Anthropic-Compatible Endpoint

If you have an Anthropic-compatible endpoint (or OpenRouter with paid Anthropic models):

```bash
export ANTHROPIC_BASE_URL="https://openrouter.ai/api"
export ANTHROPIC_AUTH_TOKEN="sk-or-v1-your_openrouter_key"
export ANTHROPIC_API_KEY="" # must be empty
```

More tool configs at **<a href="https://freellm.net/config/#claude-code" target="_blank" rel="noopener">freellm.net/config/#claude-code</a>**.
