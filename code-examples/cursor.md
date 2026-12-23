# Cursor — Free LLM API Config

Configure Cursor with any free OpenAI-compatible API in under a minute.

## Step-by-Step

1. Get a free API key from a provider in the [Free Provider Directory](../README.md#free-provider-directory).
2. Open **Cursor Settings → Models**.
3. Paste your free provider's key into **OpenAI API Key** and override **OpenAI Base URL**.
4. Under **Custom Models**, add an active model ID from the table below.

## Recommended Free Backends

### Groq (no credit card)

```text
Base URL:  https://api.groq.com/openai/v1
API Key:   gsk_your_groq_api_key
Models:    openai/gpt-oss-120b, openai/gpt-oss-20b, qwen/qwen3.8-27b
```

Get key: <a href="https://console.groq.com/keys" target="_blank" rel="noopener">console.groq.com/keys</a>.

### OpenRouter (`:free` models)

```text
Base URL:  https://openrouter.ai/api/v1
API Key:   sk-or-v1-your_openrouter_key
Models:    nvidia/nemotron-3.5-super-vl:free, nvidia/nemotron-3-ultra-550b-a55b:free
```

Get key: <a href="https://openrouter.ai/workspaces/default/keys" target="_blank" rel="noopener">openrouter.ai/workspaces/default/keys</a> (50 RPD free; 1,000 RPD after one-time $10 credit).

### NVIDIA NIM (phone verification, no card)

```text
Base URL:  https://integrate.api.nvidia.com/v1
API Key:   nvapi-your_nvidia_key
Models:    See Provider Details in README.md for current top IDs
```

Get key: <a href="https://build.nvidia.com/settings/api-keys" target="_blank" rel="noopener">build.nvidia.com/settings/api-keys</a>.

### Cloudflare Workers AI (no credit card, 10K neurons/day)

```text
Base URL:  https://api.cloudflare.com/client/v4/accounts/YOUR_ACCOUNT_ID/ai/v1
API Key:   your_cloudflare_api_token
Models:    @cf/meta/llama-3.3-70b-instruct-fp8-fast, @cf/openai/gpt-oss-120b
```

More tool configs at **<a href="https://freellm.net/config/#cursor" target="_blank" rel="noopener">freellm.net/config/#cursor</a>**.
