# 🟢 Free LLM API Live Health & Status Report

> **Catalog Data Updated:** 2027-01-02 · **Report Generated:** 2027-01-02 · Verified via <a href="https://freellm.net" target="_blank" rel="noopener">freellm.net</a>  
> **Interactive Web Dashboard:** <a href="https://freellm.net/free-llm-api-status" target="_blank" rel="noopener">https://freellm.net/free-llm-api-status</a>  
> **Machine-Readable Snapshot:** [status.json](./status.json)

---

## 📊 Summary Metrics

| Metric | Value |
| :--- | :--- |
| **Total Tracked API Providers** | **21** |
| 🟢 **Operational** | **5** (23.8%) |
| 🟡 **Degraded / Partial** | **9** |
| 🔴 **Offline** | **0** |
| ⚪ **Unverified (no recent probe)** | **7** |
| **Total Public-API Free Models** | **261** |

---

## 🩺 Provider Health Matrix

| Provider | Status | Probe Pass | Verified Protocols | Free Models | Max Context | Highlights |
| :--- | :---: | :---: | :--- | :---: | :---: | :--- |
| **NVIDIA NIM** | 🟡 Degraded | 17/39 ok | OpenAI Chat Completions | 39 | 1M | 100+ open models from NVIDIA — no credit card, 40 RPM. |
| **ModelScope** | 🟡 Degraded | 0/35 ok | OpenAI Chat Completions, OpenAI Responses | 35 | 1M | Alibaba ModelScope (CN .cn / Global .ai) — Qwen3.5, DeepSeek at 2,000 RPD free. |
| **OpenRouter** | 🟡 Degraded | 20/24 ok | OpenAI Chat Completions, OpenAI Responses | 25 | 1M | Single API key for 300+ models from every major lab. |
| **Cloudflare Workers AI** | 🟢 Operational | 24/24 ok | Cloudflare Workers AI native run, OpenAI Chat Completions | 24 | 256K | Edge AI inference — 10,000 neurons/day free tier on open models. |
| **Kilo Code** | ⚪ Unverified | Untested | OpenAI SDK-compatible (Chat Completions) | 24 | 1M | Coding-optimized API gateway — routes to the best coding model. |
| **Google Gemini** | 🟡 Degraded | 14/15 ok | Google Gemini native generateContent, OpenAI Chat Completions | 15 | 1M | Google AI Studio free tier — 1M context, native multimodal, no credit card. |
| **AMD Radeon Cloud** | ⚪ Unverified | Untested | OpenAI-compatible (Chat Completions &amp; Embeddings) and Anthropic-compatible | 15 | 1M | AMD Radeon Cloud Token Factory (CN .cn) — daily free credits, no card. |
| **Mistral AI** | 🟡 Degraded | 0/1 ok | OpenAI Chat Completions | 10 | 256K | Monthly API credits — $10 observed on a Free account; metered pricing applies. |
| **Cohere** | ⚪ Unverified | Untested | OpenAI SDK-compatible (Chat Completions v2) | 10 | 256K | Command A, Aya, and embed models — 1,000 API calls/month. |
| **OpenCode Zen** | 🟡 Degraded | 0/2 ok | OpenAI Chat Completions | 10 | 1M | OpenCode Zen provides no-card API access to coding and reasoning models for termin... |
| **Groq** | 🟢 Operational | 9/9 ok | OpenAI Chat Completions, OpenAI Responses | 9 | 131K | World's fastest LLM inference — ultra-low latency, free tier. |
| **Adaption Labs** | 🟢 Operational | 9/9 ok | OpenAI Chat Completions, OpenAI Responses | 9 | 1M | 1,000+ never-expiring free welcome credits (no card) for DeepSeek V4.1, GLM-5.3, Q... |
| **OVHcloud AI Endpoints** | 🟢 Operational | 1/1 ok | OpenAI SDK-compatible (Chat Completions) | 8 | 262K | EU-hosted free LLM APIs — GDPR compliant, no registration for anonymous tier. |
| **Agnes AI** | 🟡 Degraded | 3/7 ok | OpenAI Chat Completions, OpenAI Responses | 7 | 256K | Advanced multimodal models by Sapiens AI for agentic, visual, and creative applica... |
| **Aion Labs** | ⚪ Unverified | Untested | Aion REST API (not OpenAI-compatible) | 4 | 128K | Aion 2.0 — daily token allowance, 131K context, no credit card. |
| **Z AI (Zhipu AI)** | 🟡 Degraded | 0/4 ok | OpenAI Chat Completions | 4 | 200K | Z AI (Zhipu BigModel) — Free GLM-4.7-Flash (200K) &amp; GLM-4.6V-Flash vision API; GLM... |
| **Gonka Broker** | ⚪ Unverified | Untested | OpenAI Compatible | 4 | 400K | - |
| **LLM7.io** | 🟡 Degraded | 2/3 ok | OpenAI Chat Completions | 3 | 262K | Free OpenAI-compatible API — gpt-oss, Gemma 4 &amp; Mistral Nemo turbo tier (no card). |
| **Chutes.ai** | ⚪ Unverified | Untested | OpenAI SDK-compatible (Chat Completions) | 2 | 131K | Community-powered AI — DeepSeek-R1 and Llama 3.1 70B, no card. |
| **Glhf.chat** | 🟢 Operational | 1/1 ok | OpenAI SDK-compatible (Chat Completions) | 2 | 131K | Unlimited free inference — Llama 3.1 70B and Mixtral 8x7B. |
| **SiliconFlow** | ⚪ Unverified | Untested | OpenAI Chat Completions | 2 | 0 | SiliconFlow (CN .cn / Global .com) — Qwen, DeepSeek &amp; BGE at up to 1,000 RPM. |

---

## 🔍 Methodology & Verification Standard

1. **Public-API Scope Parity**: Counts match the public-API providers listed in `README.md` (web/CLI/IDE-only free tools are excluded from API health metrics).
2. **Live Probe Classification**: `Operational` requires all probed models to return HTTP 200 / `available`; any 404/401/403/400/timeout marks the provider `Degraded`; entries without `liveTest` data are marked `Unverified`.
3. **Daily Automatic Reconciliation**: Provider status is automatically refreshed daily alongside our model catalog.
4. **Manual Review**: Free-tier policies, credit card / phone / real-name requirements, and retiring endpoints are periodically reviewed by maintainers.

For real-time latency graphs, rate limit comparison, and copyable client configs, visit <a href="https://freellm.net/free-llm-api-status" target="_blank" rel="noopener">freellm.net/free-llm-api-status</a>.