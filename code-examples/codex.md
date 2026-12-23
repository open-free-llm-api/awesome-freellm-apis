# Codex CLI — Free LLM API Config

Point Codex CLI at a free API key, or route multiple free keys with automatic `429` failover via **[OpenLapwing](https://openlapwing.org)**.

## Quick Config (OpenAI-Compatible Providers)

### Groq (no credit card)

```bash
export OPENAI_BASE_URL="https://api.groq.com/openai/v1"
export OPENAI_API_KEY="gsk_your_groq_api_key"
codex --model "openai/gpt-oss-120b"
```

Get key: [console.groq.com/keys](https://console.groq.com/keys). Other active free models: `openai/gpt-oss-20b`, `qwen/qwen3.8-27b`.

### NVIDIA NIM (phone verification, no card)

```bash
export OPENAI_BASE_URL="https://integrate.api.nvidia.com/v1"
export OPENAI_API_KEY="nvapi-your_nvidia_key"
```

Get key: [build.nvidia.com/settings/api-keys](https://build.nvidia.com/settings/api-keys).

### OpenRouter (single key, `:free` models)

```bash
export OPENAI_BASE_URL="https://openrouter.ai/api/v1"
export OPENAI_API_KEY="sk-or-v1-your_openrouter_key"
```

Get key: [openrouter.ai/workspaces/default/keys](https://openrouter.ai/workspaces/default/keys). Free models include `nvidia/nemotron-3.5-super-vl:free` and `nvidia/nemotron-3-ultra-550b-a55b:free` (50 RPD free; 1,000 RPD after one-time $10 credit).

### Cloudflare Workers AI (no credit card, 10K neurons/day)

```bash
export OPENAI_BASE_URL="https://api.cloudflare.com/client/v4/accounts/YOUR_ACCOUNT_ID/ai/v1"
export OPENAI_API_KEY="your_cloudflare_api_token"
```

> Note: Codex CLI natively prefers OpenAI Responses (`/v1/responses`). For providers that only support Chat Completions or for automatic `429` failover, use **[OpenLapwing](https://openlapwing.org)** locally at `http://127.0.0.1:8399`.

More tool configs at **[freellm.net/config/#codex](https://freellm.net/config/#codex)**.
