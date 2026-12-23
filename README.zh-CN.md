<p align="center">
  <h1 align="center">awesome-free-llm-apis</h1>
  <!-- AUTO_STATS -->
  <p align="center"><strong>304+ 免费大模型 API，来自 23 个提供商</strong> — 一站式发现、对比、配置免费模型。</p>
<!-- END_AUTO_STATS -->
</p>

<p align="center">
  <a href="https://freellm.net" target="_blank" rel="noopener"><strong>🌐 访问 freellm.net</strong></a> —
  <a href="https://freellm.net/models/" target="_blank" rel="noopener">浏览模型</a> ·
  <a href="https://freellm.net/playground/" target="_blank" rel="noopener">在线体验</a> ·
  <a href="https://freellm.net/config/" target="_blank" rel="noopener">配置生成器</a> ·
  <a href="https://freellm.net/free-llm-api-keys/" target="_blank" rel="noopener">API 密钥</a> ·
  <a href="https://github.com/open-free-llm-api/lapwing/blob/main/README_ZH.md" target="_blank" rel="noopener"><strong>🚀 Lapwing 桌面网关</strong></a>
</p>

<p align="center">
  <img alt="Provider Logos" src="assets/provider-logos-marquee.svg" width="100%" />
</p>

  <!-- AUTO_UPDATE_BADGE -->
  <p align="center"><strong>🔄 数据从 <a href="https://freellm.net" target="_blank" rel="noopener">freellm.net</a> 自动同步</strong> — 目录数据更新: 2026-12-23 · README 生成: 2026-12-23 · <a href="./STATUS.md">🟢 存活状态 (STATUS.md)</a> · <a href="https://freellm.net/free-llm-api-status" target="_blank" rel="noopener">实时状态看板 →</a></p>
<!-- END_AUTO_UPDATE_BADGE -->

<p align="center">
  🌐 <a href="README.md">English</a> · <a href="README.zh-CN.md">简体中文</a> · <a href="README.zh-TW.md">繁體中文</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a>
</p>

---

## 为什么需要这个项目

找一个免费 LLM API，不应该翻十几个 GitHub README、注册五个不同平台、或者猜测哪些模型还有免费额度。

这个仓库是一个**结构化、机器可读的免费 LLM API 目录** — 包含速率限制、上下文窗口、一键配置代码片段和直达 API 密钥链接。每日更新。

**为什么选择这个仓库 + <a href="https://freellm.net" target="_blank" rel="noopener">freellm.net</a>：**

- ✅ **始终最新** — 数据每日自动化监控更新，不是两年前的静态列表
- ✅ **信用卡透明** — 清晰标注哪些提供商需要信用卡、手机验证，哪些完全无需
- ✅ **一键配置** — 即用代码片段覆盖 Claude Code、Cursor、Codex、Aider 等 10+ 工具
- ✅ **并排对比** — 即时对比各提供商的上下文窗口、速率限制和多模态能力

---

## 三步上手

1. **选一个提供商** — 看下方 [Provider Directory](#provider-directory)。推荐从 **Groq** 开始（免信用卡，30 RPM 免费）。
2. **获取 API Key** — 点下方 [Quick Reference](#quick-reference--base-urls--api-keys) 里任意一个 [Get Key →] 链接，注册（大多只需邮箱），复制 key。不到 1 分钟。
3. **填入代码** — 复制 base URL + model ID，粘贴到下边的 [Quick Start](#quick-start--use-any-free-api-in-30-seconds) 示例。

配置具体工具？<a href="https://freellm.net/config/#claude-code" target="_blank" rel="noopener">Claude Code</a> · <a href="https://freellm.net/config/#cursor" target="_blank" rel="noopener">Cursor</a> · <a href="https://freellm.net/config/#codex" target="_blank" rel="noopener">Codex</a> · <a href="https://freellm.net/config/#openhuman" target="_blank" rel="noopener">OpenHuman</a> · <a href="https://freellm.net/config/#opencode" target="_blank" rel="noopener">OpenCode</a> · <a href="https://freellm.net/config/#openclaw" target="_blank" rel="noopener">OpenClaw</a> — 一键配置在 <a href="https://freellm.net/config/" target="_blank" rel="noopener">freellm.net/config/</a>。

> [!TIP]
> **⚡ 领了多个免费 API Key，不想逐个手改配置、遇到 `429` 限流就中断？**
> 试试我们开源的本地 AI 网关桌面端 **[Lapwing](https://github.com/open-free-llm-api/lapwing/blob/main/README_ZH.md)**（macOS / Windows / Linux）：将 Gemini、NVIDIA NIM、OpenRouter、Groq、DeepSeek 等官方 API Key 统一聚合到本地入口（`http://127.0.0.1:8399`），支持 **Claude Code、Codex、OpenCode、Pi、Antigravity CLI、Hermes、OpenClaw 一键接管** 与 **`429` 自动故障转移**。
> → **[下载最新版本](https://github.com/open-free-llm-api/lapwing/releases/latest)** · **[GitHub 仓库](https://github.com/open-free-llm-api/lapwing)**



## 快速上手 — 30 秒接入免费 API

**没用过 API？** 最简单的方式：打开 <a href="https://console.groq.com/keys" target="_blank" rel="noopener">console.groq.com/keys</a>，用邮箱注册（无需信用卡），复制免费 key，粘贴到下面任意示例。不到一分钟就能跑起来。

以下所有提供商都暴露了 **OpenAI 兼容接口**。任何接受 `baseURL` + `apiKey` 的工具都能直接用 — 替换 base URL 和 key 即可。

### Lapwing 桌面端（Coding Agents 一键接入 + 429 自动故障转移）

不想手动改 `settings.json` / `config.toml`，或每次被免费限流打断就手动换 Key？下载开源桌面端 **[Lapwing](https://github.com/open-free-llm-api/lapwing/blob/main/README_ZH.md)**（[获取最新版本](https://github.com/open-free-llm-api/lapwing/releases/latest)），填入你的免费 API Key（或从 freellm.net Vault 一键同步），点一下即可接管 **Claude Code、Codex、OpenCode、Pi、Antigravity CLI、Hermes、OpenClaw**，全部请求走本地 `http://127.0.0.1:8399`，遇 `429` 自动切换备用渠道。

### Python (OpenAI SDK)

```python
from openai import OpenAI

client = OpenAI(
    base_url="https://api.groq.com/openai/v1",  # 免费，无需信用卡
    api_key="GROQ_API_KEY",                     # 获取: console.groq.com/keys
)

response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",            # 模型列表见下方 Best Models 表
    messages=[{"role": "user", "content": "你好！"}],
)
print(response.choices[0].message.content)
# Groq 免费额度: 30 RPM, 14,400 RPD — 个人使用绰绰有余
```

### Codex CLI

```bash
export OPENAI_BASE_URL="https://api.groq.com/openai/v1"
export OPENAI_API_KEY="your-groq-key"          # 获取: console.groq.com/keys
codex --model "llama-3.3-70b-versatile"
```

### Cursor

```
Settings → Models → Add Model
  Model name: llama-3.3-70b-versatile
  Base URL: https://api.groq.com/openai/v1
  API key: your-groq-key                       # 获取: console.groq.com/keys
```

### Claude Code

```bash
# Claude Code 需要 Anthropic 兼容接口 — 使用 OpenRouter
export ANTHROPIC_BASE_URL="https://openrouter.ai/api"
export ANTHROPIC_AUTH_TOKEN="sk-or-v1-your-key"  # openrouter.ai/keys
export ANTHROPIC_API_KEY=""                       # 必须为空
# 注意: OpenRouter 的 Anthropic 模型需充值 $10（一次性）
```

### 其他工具？

大多数 AI 开发工具都接受自定义 API 端点 — 拿到免费 key 后：

- **Claude Code** — 设 `ANTHROPIC_BASE_URL` + `ANTHROPIC_AUTH_TOKEN`。<a href="https://freellm.net/config/#claude-code" target="_blank" rel="noopener">详细配置 →</a>
- **Cursor** — Settings → Models → Add Model。<a href="https://freellm.net/config/#cursor" target="_blank" rel="noopener">详细配置 →</a>
- **Codex CLI** — 设 `OPENAI_BASE_URL` + `OPENAI_API_KEY`。<a href="https://freellm.net/config/#codex" target="_blank" rel="noopener">详细配置 →</a>
- **OpenHuman** — 编辑 `config.toml`。<a href="https://freellm.net/config/#openhuman" target="_blank" rel="noopener">详细配置 →</a>
- **Aider** — 编辑 `.aider.conf.yml`。<a href="https://freellm.net/config/#aider" target="_blank" rel="noopener">详细配置 →</a>
- **Cline**（VS Code）— API provider 设置。<a href="https://freellm.net/config/#cline" target="_blank" rel="noopener">详细配置 →</a>
- **Open WebUI** — Settings → Connections。<a href="https://freellm.net/config/#open-webui" target="_blank" rel="noopener">详细配置 →</a>

更多即用配置在 **<a href="https://freellm.net/config/" target="_blank" rel="noopener">freellm.net/config/</a>**。

> **所有提供商的 Base URL 和 API Key 链接** 见下方 [Quick Reference](#quick-reference--base-urls--api-keys)。


---

## 提供商目录 & 热门免费模型

<!-- BEGIN_PERMANENT_FREE -->
| Provider | Free Models | Credit Card? | Max Context | Modalities | Get API Key |
|---|---|---|---|---|---|
| NVIDIA NIM | 83 | Phone verification | 1M | Multimodal | <a href="https://build.nvidia.com/settings/api-keys" target="_blank" rel="noopener">→</a> |
| ModelScope | 35 | Registration | 1M | Multimodal | <a href="https://modelscope.cn/my/myaccesstoken" target="_blank" rel="noopener">→</a> |
| Cloudflare Workers AI | 25 | No | 256K | Text, Vision, Reasoning | <a href="https://dash.cloudflare.com/profile/api-tokens" target="_blank" rel="noopener">→</a> |
| OpenCode Zen | 20 | Registration | 4M | Multimodal | <a href="https://opencode.ai/auth" target="_blank" rel="noopener">→</a> |
| Kilo Code | 18 | No | 1M | Multimodal | <a href="https://app.kilo.ai/profile" target="_blank" rel="noopener">→</a> |
| Google Gemini | 15 | No | 1M | Multimodal | <a href="https://aistudio.google.com/app/apikey" target="_blank" rel="noopener">→</a> |
| LLM7.io | 11 | No | 1M | Multimodal | <a href="https://token.llm7.io" target="_blank" rel="noopener">→</a> |
| Mistral AI | 10 | No | 256K | Multimodal | <a href="https://console.mistral.ai/api-keys" target="_blank" rel="noopener">→</a> |
| Cohere | 10 | No | 256K | Text, Vision | <a href="https://dashboard.cohere.com/api-keys" target="_blank" rel="noopener">→</a> |
| Groq | 9 | No | 131K | Multimodal | <a href="https://console.groq.com/keys" target="_blank" rel="noopener">→</a> |
| OVHcloud AI Endpoints | 8 | No | 262K | Multimodal | <a href="https://www.ovhcloud.com/en/public-cloud/ai-endpoints/catalog/" target="_blank" rel="noopener">→</a> |
| Agnes AI | 6 | No | 256K | Multimodal | <a href="https://platform.agnes-ai.com/settings/apiKeys" target="_blank" rel="noopener">→</a> |
| Aion Labs | 4 | No | 128K | Text, Reasoning | <a href="https://www.aionlabs.ai/app/api-keys/" target="_blank" rel="noopener">→</a> |
| Gonka Broker | 4 | No | 400K | Multimodal | <a href="https://app.gonkabroker.com/signup" target="_blank" rel="noopener">→</a> |
| Z AI (Zhipu AI) | 4 | No | 200K | Multimodal | <a href="https://open.bigmodel.cn/usercenter/apikeys" target="_blank" rel="noopener">→</a> |
| Perch AI | 3 | No | 0 | Multimodal | - |
| Chutes.ai | 2 | No | 131K | Text, Reasoning | <a href="https://chutes.ai/" target="_blank" rel="noopener">→</a> |
| Glhf.chat | 2 | No | 131K | Text | <a href="https://glhf.chat/" target="_blank" rel="noopener">→</a> |
| Grok (xAI) | 2 | Registration | 131K | Text | <a href="https://console.x.ai/" target="_blank" rel="noopener">→</a> |
| SiliconFlow | 2 | No | 0 | Text | <a href="https://cloud.siliconflow.cn/account/ak" target="_blank" rel="noopener">→</a> |
| Ollama Cloud | 2 | No | 1M | Multimodal | <a href="https://ollama.com/settings/keys" target="_blank" rel="noopener">→</a> |
| Cline | 2 | Registration | 0 | Text, Vision, Reasoning | - |
<!-- END_PERMANENT_FREE -->

<!-- BEGIN_RENEWABLE -->
| Provider | Free Models | Credit Model | Max Context | Modalities | Get API Key |
|---|---|---|---|---|---|
| OpenRouter | 27 | Free tier + $10 topup → 1K RPD | 1M | Multimodal | <a href="https://openrouter.ai/workspaces/default/keys" target="_blank" rel="noopener">→</a> |
<!-- END_RENEWABLE -->

## 快速参考 — Base URL 与 API Key

<!-- BEGIN_QUICK_REF -->
| Provider | Base URL | Get API Key | Credit Card? |
|---|---|---|---|
| NVIDIA NIM | `https://integrate.api.nvidia.com/v1` | <a href="https://build.nvidia.com/settings/api-keys" target="_blank" rel="noopener">Get Key →</a> | Phone verification |
| ModelScope | `https://api-inference.modelscope.cn/v1` | <a href="https://modelscope.cn/my/myaccesstoken" target="_blank" rel="noopener">Get Key →</a> | Registration |
| OpenRouter | `https://openrouter.ai/api/v1` | <a href="https://openrouter.ai/workspaces/default/keys" target="_blank" rel="noopener">Get Key →</a> | No |
| Cloudflare Workers AI | `https://api.cloudflare.com/client/v4/accounts/{account_id}/ai/run` | <a href="https://dash.cloudflare.com/profile/api-tokens" target="_blank" rel="noopener">Get Key →</a> | No |
| OpenCode Zen | `https://opencode.ai/zen/v1` | <a href="https://opencode.ai/auth" target="_blank" rel="noopener">Get Key →</a> | Registration |
| Kilo Code | `https://api.kilo.ai/api/gateway` | <a href="https://app.kilo.ai/profile" target="_blank" rel="noopener">Get Key →</a> | No |
| Google Gemini | `https://generativelanguage.googleapis.com/v1beta` | <a href="https://aistudio.google.com/app/apikey" target="_blank" rel="noopener">Get Key →</a> | No |
| LLM7.io | `https://api.llm7.io/v1` | <a href="https://token.llm7.io" target="_blank" rel="noopener">Get Key →</a> | No |
| Mistral AI | `https://api.mistral.ai/v1` | <a href="https://console.mistral.ai/api-keys" target="_blank" rel="noopener">Get Key →</a> | No |
| Cohere | `https://api.cohere.com/v2` | <a href="https://dashboard.cohere.com/api-keys" target="_blank" rel="noopener">Get Key →</a> | No |
| Groq | `https://api.groq.com/openai/v1` | <a href="https://console.groq.com/keys" target="_blank" rel="noopener">Get Key →</a> | No |
| OVHcloud AI Endpoints | `https://oai.endpoints.kepler.ai.cloud.ovh.net/v1` | <a href="https://www.ovhcloud.com/en/public-cloud/ai-endpoints/catalog/" target="_blank" rel="noopener">Get Key →</a> | No |
| Agnes AI | `https://apihub.agnes-ai.com/v1` | <a href="https://platform.agnes-ai.com/settings/apiKeys" target="_blank" rel="noopener">Get Key →</a> | No |
| Aion Labs | `https://api.aionlabs.ai/v1` | <a href="https://www.aionlabs.ai/app/api-keys/" target="_blank" rel="noopener">Get Key →</a> | No |
| Gonka Broker | `https://proxy.gonkabroker.com/v1` | <a href="https://app.gonkabroker.com/signup" target="_blank" rel="noopener">Get Key →</a> | No |
| Z AI (Zhipu AI) | `https://open.bigmodel.cn/api/paas/v4` | <a href="https://open.bigmodel.cn/usercenter/apikeys" target="_blank" rel="noopener">Get Key →</a> | No |
| Perch AI | - | - | No |
| Chutes.ai | `https://llm.chutes.ai/v1` | <a href="https://chutes.ai/" target="_blank" rel="noopener">Get Key →</a> | No |
| Glhf.chat | `https://glhf.chat/api/openai/v1` | <a href="https://glhf.chat/" target="_blank" rel="noopener">Get Key →</a> | No |
| Grok (xAI) | `https://api.x.ai/v1` | <a href="https://console.x.ai/" target="_blank" rel="noopener">Get Key →</a> | Registration |
| SiliconFlow | `https://api.siliconflow.cn/v1` | <a href="https://cloud.siliconflow.cn/account/ak" target="_blank" rel="noopener">Get Key →</a> | No |
| Ollama Cloud | `https://ollama.com/v1` | <a href="https://ollama.com/settings/keys" target="_blank" rel="noopener">Get Key →</a> | No |
| Cline | - | - | Registration |
<!-- END_QUICK_REF -->

## 各提供商最佳免费模型

<!-- BEGIN_BEST_MODELS -->
| Provider | Best Free Model | Model ID | Max Context | Rate Limit |
|---|---|---|---|---|
| NVIDIA NIM | <a href="https://freellm.net/models/nvidia-nim/z-ai-glm-5-3-flash/" target="_blank" rel="noopener">z-ai/glm-5.3-flash</a> | `z-ai/glm-5.3-flash` | 1M | Up to 40 RPM |
|  | <a href="https://freellm.net/models/nvidia-nim/poolside-laguna-xs-2-1/" target="_blank" rel="noopener">poolside/laguna-xs-2.1</a> | `poolside/laguna-xs-2.1` | 262K | Up to 40 RPM |
|  | <a href="https://freellm.net/models/nvidia-nim/moonshotai-kimi-k3-1-pro/" target="_blank" rel="noopener">moonshotai/kimi-k3.1-pro</a> | `moonshotai/kimi-k3.1-pro` | 1M | Up to 40 RPM |
| ModelScope | <a href="https://freellm.net/models/modelscope/deepseek-ai%2FDeepSeek-V4.1-Flash/" target="_blank" rel="noopener">deepseek-ai/DeepSeek-V4.1-Flash</a> | `deepseek-ai/DeepSeek-V4.1-Flash` | 8K | - |
|  | <a href="https://freellm.net/models/modelscope/nex-agi%2FNex-N2.5-mini/" target="_blank" rel="noopener">nex-agi/Nex-N2.5-mini</a> | `nex-agi/Nex-N2.5-mini` | 8K | - |
|  | <a href="https://freellm.net/models/modelscope/nex-agi%2FNex-N2.5-Pro/" target="_blank" rel="noopener">nex-agi/Nex-N2.5-Pro</a> | `nex-agi/Nex-N2.5-Pro` | 8K | - |
| OpenRouter | <a href="https://freellm.net/models/openrouter/stealth-crouton-alpha/" target="_blank" rel="noopener">Crouton Alpha</a> | `stealth/crouton-alpha` | 1M | See provider |
|  | <a href="https://freellm.net/models/openrouter/nvidia-nemotron-3.5-super-vl/" target="_blank" rel="noopener">NVIDIA: Nemotron 3.5 Super VL (free)</a> | `nvidia/nemotron-3.5-super-vl:free` | 1M | See provider |
|  | <a href="https://freellm.net/models/openrouter/nvidia-nemotron-3-ultra-550b-a55b/" target="_blank" rel="noopener">NVIDIA: Nemotron 3 Ultra (free)</a> | `nvidia/nemotron-3-ultra-550b-a55b:free` | 1M | See provider |
| Cloudflare Workers AI | <a href="https://freellm.net/models/cloudflare-workers-ai/%40cf%2Fdeepseek-ai%2Fdeepseek-v4.1-flash-1017/" target="_blank" rel="noopener">@cf/deepseek-ai/deepseek-v4.1-flash-1017</a> | `@cf/deepseek-ai/deepseek-v4.1-flash-1017` | 8K | - |
|  | <a href="https://freellm.net/models/cloudflare-workers-ai/%40cf%2Fdeepseek-ai%2Fdeepseek-v4.1-flash-1214/" target="_blank" rel="noopener">@cf/deepseek-ai/deepseek-v4.1-flash-1214</a> | `@cf/deepseek-ai/deepseek-v4.1-flash-1214` | 8K | - |
|  | <a href="https://freellm.net/models/cloudflare-workers-ai/%40cf%2Fthinkingmachines%2Finkling-2-small/" target="_blank" rel="noopener">@cf/thinkingmachines/inkling-2-small</a> | `@cf/thinkingmachines/inkling-2-small` | 8K | - |
| OpenCode Zen | <a href="https://freellm.net/models/opencode/flint-v1-1-free/" target="_blank" rel="noopener">Flint 1.1 Free</a> | `flint-v1.1-free` | 262K | See provider |
|  | <a href="https://freellm.net/models/opencode/muse-ember-1-1-free/" target="_blank" rel="noopener">Muse Ember 1.1 Free</a> | `muse-ember-1.1-free` | 1M | See provider |
|  | <a href="https://freellm.net/models/opencode/mimo-v2-6-flash-free/" target="_blank" rel="noopener">MiMo-V2.6-Flash Free</a> | `mimo-v2.6-flash-free` | 200K | See provider |
| Kilo Code | <a href="https://freellm.net/models/kilo-code/dots-studio-dots-3-note-preview-free/" target="_blank" rel="noopener">dots-studio/dots-3-note-preview:free</a> | `dots-studio-dots-3-note-preview-free` | 512K | 200 req/hr |
|  | <a href="https://freellm.net/models/kilo-code/recursive-flint-v1-0-free/" target="_blank" rel="noopener">recursive/flint-v1.0:free</a> | `recursive/flint-v1.0:free` | 262K | 200 req/hr |
|  | <a href="https://freellm.net/models/kilo-code/xingchen-agi-xing4-0-29b-a4b-free/" target="_blank" rel="noopener">xingchen-agi/xing4.0-29b-a4b:free</a> | `xingchen-agi/xing4.0-29b-a4b:free` | 262K | 200 req/hr |
| Google Gemini | <a href="https://freellm.net/models/google-gemini/gemini-helium/" target="_blank" rel="noopener">Gemini Helium</a> | `gemini-helium` | 1M | Varies by model and account |
|  | <a href="https://freellm.net/models/google-gemini/gemini-4-hydrogen/" target="_blank" rel="noopener">Gemini 4 Hydrogen</a> | `gemini-4-hydrogen` | 1M | Varies by model and account |
|  | <a href="https://freellm.net/models/google-gemini/gemini-3-8-flash/" target="_blank" rel="noopener">Gemini 3.8 Flash</a> | `gemini-3.8-flash` | 1M | - |
| LLM7.io | <a href="https://freellm.net/models/llm7-io/GLM-5.3-Flash/" target="_blank" rel="noopener">GLM-5.3-Flash</a> | `glm-5.3-flash` | 1M | - |
|  | <a href="https://freellm.net/models/llm7-io/deepseek-v4-pro/" target="_blank" rel="noopener">DeepSeek V4 Pro</a> | `deepseek-v4-pro` | 1M | - |
|  | <a href="https://freellm.net/models/llm7-io/deepseek-v4-flash-0731/" target="_blank" rel="noopener">DeepSeek-V4-Flash-0731</a> | `DeepSeek-V4-Flash-0731` | 400K | 60 RPM, 250 req/hr (free token) |
| Mistral AI | <a href="https://freellm.net/models/mistral-ai/codestral/" target="_blank" rel="noopener">Codestral</a> | `codestral` | 128K | ~1 RPS, 500K TPM |
|  | <a href="https://freellm.net/models/mistral-ai/mistral-medium-3-5-128b/" target="_blank" rel="noopener">Mistral Medium 3.5 (128B)</a> | `mistral-medium-3-5-128b` | 256K | ~1 RPS, 500K TPM |
|  | <a href="https://freellm.net/models/mistral-ai/mistral-small-4/" target="_blank" rel="noopener">Mistral Small 4</a> | `mistral-small-4` | 256K | ~1 RPS, 500K TPM |
| Cohere | <a href="https://freellm.net/models/cohere/command-r7b-arabic/" target="_blank" rel="noopener">Command R7B Arabic</a> | `command-r7b-arabic` | 128K | 20 RPM |
|  | <a href="https://freellm.net/models/cohere/command-r/" target="_blank" rel="noopener">Command R+</a> | `command-r` | 128K | 20 RPM |
|  | <a href="https://freellm.net/models/cohere/command-r7b/" target="_blank" rel="noopener">Command R7B</a> | `command-r7b` | 128K | 20 RPM |
| Groq | <a href="https://freellm.net/models/groq/openai-gpt-oss-safeguard-20b-2/" target="_blank" rel="noopener">GPT-OSS Safeguard 20B</a> | `openai/gpt-oss-safeguard-20b` | 131K | 3 RPM, 1,000 RPD, 2,000 TPM, 200,000 TPD |
|  | <a href="https://freellm.net/models/groq/openai-gpt-oss-20b-2/" target="_blank" rel="noopener">GPT-OSS 20B</a> | `openai/gpt-oss-20b` | 131K | 30 RPM, 1,000 RPD, 8,000 TPM, 200,000 TPD |
|  | <a href="https://freellm.net/models/groq/openai-gpt-oss-120b-2/" target="_blank" rel="noopener">GPT-OSS 120B</a> | `openai/gpt-oss-120b` | 131K | 30 RPM, 1,000 RPD, 8,000 TPM, 200,000 TPD |
| OVHcloud AI Endpoints | <a href="https://freellm.net/models/ovhcloud-ai-endpoints/qwen3-8-27b/" target="_blank" rel="noopener">Qwen3.8-27B</a> | `qwen3.8-27b` | 262K | 2 RPM (anonymous) |
|  | <a href="https://freellm.net/models/ovhcloud-ai-endpoints/qwen3-6-27b/" target="_blank" rel="noopener">Qwen3.6-27B</a> | `qwen3.6-27b` | 262K | 2 RPM (anonymous) |
|  | <a href="https://freellm.net/models/ovhcloud-ai-endpoints/qwen3-5-9b/" target="_blank" rel="noopener">Qwen3.5-9B</a> | `qwen3.5-9b` | 262K | 2 RPM (anonymous) |
| Agnes AI | <a href="https://freellm.net/models/agnes-ai/agnes-video-2.5-flash/" target="_blank" rel="noopener">agnes-video-2.5-flash</a> | `agnes-video-2.5-flash` | 4K | 2 RPM |
|  | <a href="https://freellm.net/models/agnes-ai/agnes-3.0-flash/" target="_blank" rel="noopener">agnes-3.0-flash</a> | `agnes-3.0-flash` | 256K | Dynamic (30 RPM) |
|  | <a href="https://freellm.net/models/agnes-ai/agnes-2.5-flash/" target="_blank" rel="noopener">agnes-2.5-flash</a> | `agnes-2.5-flash` | 256K | Dynamic (30 RPM) |
| Aion Labs | <a href="https://freellm.net/models/aion-labs/aion-labs-aion-3-0-mini/" target="_blank" rel="noopener">aion-labs/aion-3.0-mini</a> | `aion-labs-aion-3-0-mini` | 128K | 15 RPM, 20K TPD |
|  | <a href="https://freellm.net/models/aion-labs/aion-labs-aion-3-0/" target="_blank" rel="noopener">aion-labs/aion-3.0</a> | `aion-labs-aion-3-0` | 128K | 15 RPM, 20K TPD |
|  | <a href="https://freellm.net/models/aion-labs/aion-labs-aion-2-0/" target="_blank" rel="noopener">aion-labs/aion-2.0</a> | `aion-labs-aion-2-0` | 128K | 15 RPM, 20K TPD |
| Gonka Broker | <a href="https://freellm.net/models/gonka-broker/zai-org-glm-5-3-flash/" target="_blank" rel="noopener">zai-org/GLM-5.3-Flash</a> | `zai-org-glm-5-3-flash` | 400K | ~1M tokens/mo (shared, varies by model) |
|  | <a href="https://freellm.net/models/gonka-broker/deepseek-ai-deepseek-v4-flash-0731/" target="_blank" rel="noopener">deepseek-ai/DeepSeek-V4-Flash-0731</a> | `deepseek-ai-deepseek-v4-flash-0731` | 400K | ~1M tokens/mo (shared, varies by model) |
|  | <a href="https://freellm.net/models/gonka-broker/minimaxai-minimax-m2-7/" target="_blank" rel="noopener">MiniMaxAI/MiniMax-M2.7</a> | `minimaxai-minimax-m2-7` | 200K | ~1M tokens/mo (shared, varies by model) |
| Z AI (Zhipu AI) | <a href="https://freellm.net/models/z-ai-zhipu-ai/glm-4-7-flash/" target="_blank" rel="noopener">GLM-4.7-Flash</a> | `glm-4.7` | 200K | 1 concurrent request |
|  | <a href="https://freellm.net/models/z-ai-zhipu-ai/glm-4-6v-flash/" target="_blank" rel="noopener">GLM-4.6V-Flash</a> | `glm-4.6` | 128K | 1 concurrent request |
|  | <a href="https://freellm.net/models/z-ai-zhipu-ai/glm-4-5-air/" target="_blank" rel="noopener">GLM-4.5-Air</a> | `glm-4.5-air` | 131K | - |
| Perch AI | <a href="https://freellm.net/models/perch-ai/perch-ai-deepseek-v4-1-flash-1017/" target="_blank" rel="noopener">DeepSeek V4.1 Flash 1017</a> | `perch-ai/deepseek-v4.1-flash-1017` | 0 | See provider |
|  | <a href="https://freellm.net/models/perch-ai/perch-ai-crouton-alpha/" target="_blank" rel="noopener">Crouton Alpha</a> | `perch-ai/crouton-alpha` | 0 | See provider |
|  | <a href="https://freellm.net/models/perch-ai/perch-ai-glm-5-3-flash/" target="_blank" rel="noopener">GLM 5.3 Flash</a> | `perch-ai/glm-5.3-flash` | 0 | See provider |
| Chutes.ai | <a href="https://freellm.net/models/chutes-ai/deepseek-ai-deepseek-r1/" target="_blank" rel="noopener">DeepSeek-R1</a> | `deepseek-ai/DeepSeek-R1` | 131K | Community-powered, no hard cap |
|  | <a href="https://freellm.net/models/chutes-ai/meta-llama-meta-llama-3-1-70b-instruct/" target="_blank" rel="noopener">Llama 3.1 70B</a> | `meta-llama/Meta-Llama-3.1-70B-Instruct` | 131K | Community-powered, no hard cap |
| Glhf.chat | <a href="https://freellm.net/models/glhf-chat/meta-llama-meta-llama-3-1-70b-instruct-2/" target="_blank" rel="noopener">Llama 3.1 70B</a> | `meta-llama/Meta-Llama-3.1-70B-Instruct` | 131K | Unlimited for free models |
|  | <a href="https://freellm.net/models/glhf-chat/mistralai-mixtral-8x7b-instruct-v0-1/" target="_blank" rel="noopener">Mixtral 8x7B</a> | `mistralai/Mixtral-8x7B-Instruct-v0.1` | 32K | Unlimited for free models |
| Grok (xAI) | <a href="https://freellm.net/models/grok-(xai)/grok-2-mini/" target="_blank" rel="noopener">Grok-2 Mini</a> | `grok-2-mini` | 131K | $25/month free credits, resets monthly |
|  | <a href="https://freellm.net/models/grok-(xai)/grok-2/" target="_blank" rel="noopener">Grok-2</a> | `grok-2` | 131K | $25/month free credits, resets monthly |
| SiliconFlow | <a href="https://freellm.net/models/siliconflow/tencent-hunyuan-mt-7b/" target="_blank" rel="noopener">tencent/Hunyuan-MT-7B</a> | `tencent-hunyuan-mt-7b` | 0 | - |
|  | <a href="https://freellm.net/models/siliconflow/xingchenagi-xing4-0-29b/" target="_blank" rel="noopener">XingChenAGI/Xing4.0-29B</a> | `xingchenagi-xing4-0-29b` | 0 | - |
| Ollama Cloud | <a href="https://freellm.net/models/ollama-cloud/deepseek-v4-pro/" target="_blank" rel="noopener">deepseek-v4-pro</a> | `deepseek-v4-pro:0813` | 1M | Session/weekly limits (unpublished) |
|  | <a href="https://freellm.net/models/ollama-cloud/minimax-m3/" target="_blank" rel="noopener">minimax-m3</a> | `minimax-m3` | 512K | Session/weekly limits (unpublished) |
| Cline | <a href="https://freellm.net/models/cline/nvidia-nemotron-3-5-lightning-free/" target="_blank" rel="noopener">Nemotron 3.5 Lightning</a> | `nvidia/nemotron-3.5-lightning-free` | 0 | See provider |
|  | <a href="https://freellm.net/models/cline/cline-free-nemotron-3-5-super-vl/" target="_blank" rel="noopener">cline-free/nemotron-3.5-super-vl</a> | `cline-free/nemotron-3.5-super-vl` | 0 | See provider |
<!-- END_BEST_MODELS -->



### 热门免费模型

<!-- BEGIN_TOP_MODELS -->
| Model | Provider | Context | Weekly Usage |
|---|---|---|---|
| <a href="https://freellm.net/models/openrouter/stealth-crouton-alpha/" target="_blank" rel="noopener">Crouton Alpha</a> | OpenRouter | 1M | 4265B tokens |
| <a href="https://freellm.net/models/openrouter/nvidia-nemotron-3.5-super-vl/" target="_blank" rel="noopener">NVIDIA: Nemotron 3.5 Super VL (free)</a> | OpenRouter | 1M | 4257B tokens |
| <a href="https://freellm.net/models/openrouter/nvidia-nemotron-3-ultra-550b-a55b/" target="_blank" rel="noopener">NVIDIA: Nemotron 3 Ultra (free)</a> | OpenRouter | 1M | 2316B tokens |
| <a href="https://freellm.net/models/openrouter/dots-studio-dots-3-note-preview/" target="_blank" rel="noopener">Dots Studio: Dots3-Note Preview (free)</a> | OpenRouter | 512K | 738B tokens |
| <a href="https://freellm.net/models/openrouter/stealth-tinsel-alpha/" target="_blank" rel="noopener">Tinsel Alpha</a> | OpenRouter | 1M | 686B tokens |
| <a href="https://freellm.net/models/openrouter/nvidia-nemotron-3.5-lightning/" target="_blank" rel="noopener">NVIDIA: Nemotron 3.5 Lightning (free)</a> | OpenRouter | 1M | 547B tokens |
| <a href="https://freellm.net/models/openrouter/recursive-flint-v1.1/" target="_blank" rel="noopener">Recursive: Flint 1.1 (free)</a> | OpenRouter | 262K | 410B tokens |
| <a href="https://freellm.net/models/openrouter/nvidia-nemotron-3-nano-omni-30b-a3b-reasoning/" target="_blank" rel="noopener">NVIDIA: Nemotron 3 Nano Omni (free)</a> | OpenRouter | 256K | 234B tokens |
| <a href="https://freellm.net/models/openrouter/recursive-flint-v1.0/" target="_blank" rel="noopener">Recursive: Flint (free)</a> | OpenRouter | 262K | 192B tokens |
| <a href="https://freellm.net/models/openrouter/cohere-north-mini-code/" target="_blank" rel="noopener">Cohere: North Mini Code (free)</a> | OpenRouter | 256K | 189B tokens |
<!-- END_TOP_MODELS -->

---

## 参与贡献

欢迎贡献！

- **补充缺失的免费模型** — 提交 <a href="https://github.com/open-free-llm-api/awesome-free-llm-apis/issues" target="_blank" rel="noopener">issue</a> 或 PR
- **修正不准确的数据** — 速率限制会变、提供商会升级，欢迎 PR
- **添加配置代码片段** — 有你常用工具的配置方案？添加到 `code-examples/`

### 收录标准

模型列入本列表需满足：
1. 提供商明确提供**免费层**（不仅仅是试用额度）
2. API **公开可访问**（无需候补、封闭内测、或逆向工程）
3. 试用额度：明确标注且最低 $1 额度

---

## 链接

- 🌐 **在线网站**: <a href="https://freellm.net" target="_blank" rel="noopener">freellm.net</a> — 搜索、对比、在线体验、配置生成器
- 🔑 **API 密钥目录**: <a href="https://freellm.net/free-llm-api-keys/" target="_blank" rel="noopener">freellm.net/free-llm-api-keys/</a>
- ⚙️ **配置生成器**: <a href="https://freellm.net/config/" target="_blank" rel="noopener">freellm.net/config/</a>
- 🎮 **在线体验**: <a href="https://freellm.net/playground/" target="_blank" rel="noopener">freellm.net/playground/</a>
- 📊 **模型对比**: <a href="https://freellm.net/compare/" target="_blank" rel="noopener">freellm.net/compare/</a>
- 🐍 **Python 包**: <a href="https://github.com/open-free-llm-api/free-llm-models-python" target="_blank" rel="noopener">free-llm-models</a>

## 许可证

MIT © <a href="https://github.com/open-free-llm-api" target="_blank" rel="noopener">open-free-llm-api</a>

---

<p align="center">
  <sub>数据每日自动更新 · 最后更新: <!-- AUTO_LAST_UPDATED -->
2026-12-23
<!-- END_AUTO_LAST_UPDATED --></sub>
</p>
