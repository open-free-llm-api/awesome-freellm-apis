<h1 align="center">awesome-free-llm-apis</h1>

<p align="center">
  <a href="https://awesome.re" target="_blank" rel="noopener"><img src="https://awesome.re/badge-flat2.svg" alt="Awesome" /></a>
</p>

<!-- AUTO_STATS -->
  <p align="center"><strong>261+ API LLM gratuites de 21 fournisseurs</strong> — synchronisées chaque jour · testées tous les 3 jours · vérifiées manuellement.</p>
<!-- END_AUTO_STATS -->

<p align="center">
  <sub>Toutes ces API gratuites fonctionnent ensemble dans <a href="https://github.com/open-free-llm-api/openlapwing" target="_blank" rel="noopener">OpenLapwing</a> — un seul endpoint, zéro interruption 429.</sub>
</p>

<p align="center">
  <a href="https://freellm.net" target="_blank" rel="noopener"><strong>🌐 freellm.net</strong></a> ·
  <a href="https://freellm.net/models/" target="_blank" rel="noopener">Modèles</a> ·
  <a href="https://freellm.net/playground" target="_blank" rel="noopener">Playground</a> ·
  <a href="https://freellm.net/config/" target="_blank" rel="noopener">Configurateur</a> ·
  <a href="https://freellm.net/free-llm-api-keys" target="_blank" rel="noopener">Clés API</a> ·
  <a href="./STATUS.md" target="_blank" rel="noopener">🟢 Statut</a>
</p>

<p align="center">
  <img alt="Provider Logos" src="assets/provider-logos-marquee.svg" width="100%" />
</p>

<p align="center">
  <sub><a href="README.md" target="_blank" rel="noopener">English</a> · <a href="README.zh-CN.md" target="_blank" rel="noopener">简体中文</a> · <a href="README.zh-TW.md" target="_blank" rel="noopener">繁體中文</a> · <a href="README.ja.md" target="_blank" rel="noopener">日本語</a> · <a href="README.ko.md" target="_blank" rel="noopener">한국어</a> · <a href="README.de.md" target="_blank" rel="noopener">Deutsch</a> · <a href="README.fr.md" target="_blank" rel="noopener">Français</a></sub>
</p>

---

<p align="center"><sub>Gratuit et synchronisé chaque jour · &#126;79K vues GitHub/mois (&#126;39K développeurs) · <a href="https://freellm.net/submit" target="_blank" rel="noopener">Sponsoriser cette liste →</a></sub></p>

## Sommaire

- [Fournisseurs gratuits](#free-provider-directory)
- [Modèles gratuits populaires](#modèles-gratuits-populaires)
- [Détails des fournisseurs](#détails-des-fournisseurs)
- [Configuration en un clic](#configuration-en-un-clic)
- [Contribuer](#contribuer)

<a id="free-provider-directory"></a>

<!-- AUTO_DIRECTORY_HEADING -->
## 21 Fournisseurs gratuits
<!-- END_AUTO_DIRECTORY_HEADING -->

<!-- AUTO_UPDATE_BADGE -->
<sub>🔄 Synchronisé depuis <a href="https://freellm.net" target="_blank" rel="noopener">freellm.net</a> · Données : 2027-01-02 · README généré : 2027-01-02 · <a href="./STATUS.md" target="_blank" rel="noopener">🟢 Statut</a> · <a href="https://freellm.net/free-llm-api-status" target="_blank" rel="noopener">Tableau de bord →</a></sub>
<!-- END_AUTO_UPDATE_BADGE -->

<!-- BEGIN_PROVIDER_DIRECTORY -->
| Provider | Models | Access | Max Ctx | Modalities | Guide | API Key |
| :--- | :---: | :--- | :---: | :--- | :---: | :---: |
| [NVIDIA NIM](#nvidia-nim) | 39 | Phone verify | 1M | Text, Img, Aud, Vid, Embed | <a href="https://freellm.net/providers/nvidia-nim" target="_blank" rel="noopener">Guide →</a> | <a href="https://build.nvidia.com/settings/api-keys" target="_blank" rel="noopener">Key →</a> |
| [ModelScope](#modelscope) <sub>CN/Global</sub> | 35 | Phone + ID | 1M | Text, Img, Vid | <a href="https://freellm.net/providers/modelscope" target="_blank" rel="noopener">Guide →</a> | <a href="https://modelscope.ai/my/myaccesstoken" target="_blank" rel="noopener">Key →</a> |
| [OpenRouter](#openrouter) | 25 | Free* | 1M | Text, Img, Aud, Vid, PDF | <a href="https://freellm.net/providers/openrouter" target="_blank" rel="noopener">Guide →</a> | <a href="https://openrouter.ai/workspaces/default/keys" target="_blank" rel="noopener">Key →</a> |
| [Cloudflare Workers AI](#cloudflare-workers-ai) | 24 | No card | 256K | Text, Img | <a href="https://freellm.net/providers/cloudflare-workers-ai" target="_blank" rel="noopener">Guide →</a> | <a href="https://dash.cloudflare.com/profile/api-tokens" target="_blank" rel="noopener">Key →</a> |
| [Kilo Code](#kilo-code) | 24 | No card | 1M | Text, Img, Aud, Vid | <a href="https://freellm.net/providers/kilo-code" target="_blank" rel="noopener">Guide →</a> | <a href="https://app.kilo.ai/profile" target="_blank" rel="noopener">Key →</a> |
| [AMD Radeon Cloud](#amd-radeon-cloud) <sub>CN</sub> | 15 | Phone verify | 1M | Text, Img, Embed | <a href="https://freellm.net/providers/amd" target="_blank" rel="noopener">Guide →</a> | <a href="https://developer.amd.com.cn/radeon/tokenfactory" target="_blank" rel="noopener">Key →</a> |
| [Google Gemini](#google-gemini) | 15 | No card | 1M | Text, Img, Aud, Vid, PDF | <a href="https://freellm.net/providers/google-gemini" target="_blank" rel="noopener">Guide →</a> | <a href="https://aistudio.google.com/app/apikey" target="_blank" rel="noopener">Key →</a> |
| [Cohere](#cohere) | 10 | No card | 256K | Text, Img | <a href="https://freellm.net/providers/cohere" target="_blank" rel="noopener">Guide →</a> | <a href="https://dashboard.cohere.com/api-keys" target="_blank" rel="noopener">Key →</a> |
| [Mistral AI](#mistral-ai) | 10 | Credits† | 256K | Text, Img, PDF | <a href="https://freellm.net/providers/mistral-ai" target="_blank" rel="noopener">Guide →</a> | <a href="https://console.mistral.ai/api-keys" target="_blank" rel="noopener">Key →</a> |
| [OpenCode Zen](#opencode-zen) | 10 | No card | 1M | Text, Img | <a href="https://freellm.net/providers/opencode" target="_blank" rel="noopener">Guide →</a> | <a href="https://opencode.ai/auth" target="_blank" rel="noopener">Key →</a> |
| [Adaption Labs](#adaption-labs) | 9 | Credits† | 1M | Text, Img | <a href="https://freellm.net/providers/adaption-labs" target="_blank" rel="noopener">Guide →</a> | <a href="https://adaptionlabs.ai" target="_blank" rel="noopener">Key →</a> |
| [Groq](#groq) | 9 | No card | 131K | Text, Img, Aud, Vid | <a href="https://freellm.net/providers/groq" target="_blank" rel="noopener">Guide →</a> | <a href="https://console.groq.com/keys" target="_blank" rel="noopener">Key →</a> |
| [OVHcloud AI Endpoints](#ovhcloud-ai-endpoints) | 8 | No card | 262K | Text, Img, Vid | <a href="https://freellm.net/providers/ovhcloud-ai-endpoints" target="_blank" rel="noopener">Guide →</a> | <a href="https://www.ovhcloud.com/en/public-cloud/ai-endpoints/catalog/" target="_blank" rel="noopener">Key →</a> |
| [Agnes AI](#agnes-ai) | 7 | No card | 256K | Text, Img, Vid | <a href="https://freellm.net/providers/agnes-ai" target="_blank" rel="noopener">Guide →</a> | <a href="https://platform.agnes-ai.com/settings/apiKeys" target="_blank" rel="noopener">Key →</a> |
| [Aion Labs](#aion-labs) | 4 | No card | 128K | Text, Reason | <a href="https://freellm.net/providers/aion-labs" target="_blank" rel="noopener">Guide →</a> | <a href="https://www.aionlabs.ai/app/api-keys/" target="_blank" rel="noopener">Key →</a> |
| [Gonka Broker](#gonka-broker) | 4 | No card | 400K | Text, Img, Vid, PDF | <a href="https://freellm.net/providers/gonka-broker" target="_blank" rel="noopener">Guide →</a> | <a href="https://app.gonkabroker.com/signup" target="_blank" rel="noopener">Key →</a> |
| [Z AI (Zhipu AI)](#z-ai-zhipu-ai) | 4 | Phone verify | 200K | Text, Img, Vid | <a href="https://freellm.net/providers/z-ai-zhipu-ai" target="_blank" rel="noopener">Guide →</a> | <a href="https://open.bigmodel.cn/usercenter/apikeys" target="_blank" rel="noopener">Key →</a> |
| [LLM7.io](#llm7io) | 3 | No card | 262K | Text, Img | <a href="https://freellm.net/providers/llm7-io" target="_blank" rel="noopener">Guide →</a> | <a href="https://token.llm7.io" target="_blank" rel="noopener">Key →</a> |
| [Chutes.ai](#chutesai) | 2 | No card | 131K | Text, Reason | <a href="https://freellm.net/providers/chutes-ai" target="_blank" rel="noopener">Guide →</a> | <a href="https://chutes.ai/" target="_blank" rel="noopener">Key →</a> |
| [Glhf.chat](#glhfchat) | 2 | No card | 131K | Text | <a href="https://freellm.net/providers/glhf-chat" target="_blank" rel="noopener">Guide →</a> | <a href="https://glhf.chat/" target="_blank" rel="noopener">Key →</a> |
| [SiliconFlow](#siliconflow) <sub>CN/Global</sub> | 2 | Phone verify | — | Text | <a href="https://freellm.net/providers/siliconflow" target="_blank" rel="noopener">Guide →</a> | <a href="https://cloud.siliconflow.com/account/ak" target="_blank" rel="noopener">Key →</a> |

<sub>*OpenRouter : 50 RPD gratuits ; un crédit unique de 10 $ débloque 1 000 RPD. †Offres à crédits : Mistral AI offre des crédits mensuels, Adaption Labs des crédits de bienvenue sans expiration (facturation à l'usage). RPM = req/min · RPD = req/jour · TPM = tokens/min · TPD = tokens/jour.</sub>

<sub>Outils gratuits sans API publique (web / CLI / IDE uniquement) : Cline · Perch AI</sub>
<!-- END_PROVIDER_DIRECTORY -->

---

## Modèles gratuits populaires

Utilisation hebdomadaire de tokens suivie chaque jour via <a href="https://freellm.net" target="_blank" rel="noopener">freellm.net</a>.

<!-- BEGIN_TOP_MODELS -->
| Model | Provider | Context | Weekly Usage |
|---|---|---|---|
| <a href="https://freellm.net/models/openrouter/stealth-crouton-alpha" target="_blank" rel="noopener">Crouton Alpha</a> | OpenRouter | 1M | 4265B tokens |
| <a href="https://freellm.net/models/openrouter/nvidia-nemotron-3-5-super-vl" target="_blank" rel="noopener">NVIDIA: Nemotron 3.5 Super VL (free)</a> | OpenRouter | 1M | 2845B tokens |
| <a href="https://freellm.net/models/openrouter/particle-ai-particle-1" target="_blank" rel="noopener">Particle AI: Particle-1 (free)</a> | OpenRouter | 1M | 754B tokens |
| <a href="https://freellm.net/models/openrouter/dots-studio-dots-3-note-preview" target="_blank" rel="noopener">Dots Studio: Dots3-Note Preview (free)</a> | OpenRouter | 512K | 738B tokens |
| <a href="https://freellm.net/models/openrouter/stealth-tinsel-alpha" target="_blank" rel="noopener">Tinsel Alpha</a> | OpenRouter | 1M | 686B tokens |
| <a href="https://freellm.net/models/openrouter/z-ai-glm-5-3" target="_blank" rel="noopener">Z.ai: GLM 5.3 (free)</a> | OpenRouter | 1M | 553B tokens |
| <a href="https://freellm.net/models/nvidia-nim/z-ai-glm-5-3-flash" target="_blank" rel="noopener">z-ai/glm-5.3-flash</a> | NVIDIA NIM | 1M | 553B tokens |
| <a href="https://freellm.net/models/openrouter/nvidia-nemotron-3-ultra-550b-a55b" target="_blank" rel="noopener">NVIDIA: Nemotron 3 Ultra (free)</a> | OpenRouter | 1M | 522B tokens |
| <a href="https://freellm.net/models/openrouter/nvidia-nemotron-3-5-lightning" target="_blank" rel="noopener">NVIDIA: Nemotron 3.5 Lightning (free)</a> | OpenRouter | 1M | 520B tokens |
| <a href="https://freellm.net/models/openrouter/recursive-flint-v1-1" target="_blank" rel="noopener">Recursive: Flint 1.1 (free)</a> | OpenRouter | 262K | 397B tokens |
<!-- END_TOP_MODELS -->

---

## Détails des fournisseurs

Comparez les offres gratuites permanentes, les fenêtres de contexte et les clés API gratuites. Cliquez sur le nom d'un fournisseur pour voir ses caractéristiques complètes sur freellm.net, ou sur **Obtenir la clé →** pour accéder directement à sa console. La plupart proposent un endpoint compatible OpenAI.

<!-- BEGIN_PROVIDER_DETAILS -->
> **API des fournisseurs** — API gratuites exploitées directement par les laboratoires qui entraînent les modèles.

<a id="google-gemini"></a>

### <img src="assets/logos/google-gemini.png" width="24" height="24" align="absmiddle" alt="" /> <a href="https://freellm.net/providers/google-gemini" target="_blank" rel="noopener">Google Gemini</a>

Google AI Studio free tier — 1M context, native multimodal, no credit card.

Base URL: `https://generativelanguage.googleapis.com/v1beta` · <strong><a href="https://aistudio.google.com/app/apikey" target="_blank" rel="noopener">Obtenir la clé →</a></strong>

| Model ID | Context | Max Output | Modality | Rate Limit |
| :--- | :---: | :---: | :--- | :--- |
| <a href="https://freellm.net/models/google-gemini/gemini-helium" target="_blank" rel="noopener"><code>gemini-helium</code></a> | 1M | 65K | Text, Img, Aud, Vid, PDF | Varies by model and account |
| <a href="https://freellm.net/models/google-gemini/gemini-4-hydrogen" target="_blank" rel="noopener"><code>gemini-4-hydrogen</code></a> | 1M | 65K | Text, Img, Aud, Vid, PDF | Varies by model and account |
| <a href="https://freellm.net/models/google-gemini/gemini-3-8-flash" target="_blank" rel="noopener"><code>gemini-3.8-flash</code></a> | 1M | 65K | Text, Img, Aud, Vid, PDF | - |
| <a href="https://freellm.net/models/google-gemini/gemini-3-7-flash" target="_blank" rel="noopener"><code>gemini-3.7-flash</code></a> | 1M | 65K | Text, Img, Aud, Vid, PDF | - |
| <a href="https://freellm.net/models/google-gemini/gemini-3-6-flash" target="_blank" rel="noopener"><code>gemini-3.6-flash</code></a> | 1M | 65K | Text, Img, Aud, Vid, PDF | - |

<sub>+ 10 autres modèles → <a href="https://freellm.net/providers/google-gemini" target="_blank" rel="noopener">Tout voir sur freellm.net</a></sub>

<a id="cohere"></a>

### <img src="assets/logos/cohere.png" width="24" height="24" align="absmiddle" alt="" /> <a href="https://freellm.net/providers/cohere" target="_blank" rel="noopener">Cohere</a>

Command A, Aya, and embed models — 1,000 API calls/month.

Base URL: `https://api.cohere.com/v2` · <strong><a href="https://dashboard.cohere.com/api-keys" target="_blank" rel="noopener">Obtenir la clé →</a></strong>

| Model ID | Context | Max Output | Modality | Rate Limit |
| :--- | :---: | :---: | :--- | :--- |
| <a href="https://freellm.net/models/cohere/command-r7b-arabic" target="_blank" rel="noopener"><code>command-r7b-arabic</code></a> | 128K | 4K | Text | 20 RPM |
| <a href="https://freellm.net/models/cohere/command-r" target="_blank" rel="noopener"><code>command-r</code></a> | 128K | 4K | Text | 20 RPM |
| <a href="https://freellm.net/models/cohere/command-r7b" target="_blank" rel="noopener"><code>command-r7b</code></a> | 128K | 4K | Text | 20 RPM |
| <a href="https://freellm.net/models/cohere/command-a-218b" target="_blank" rel="noopener"><code>command-a-218b</code></a> | 128K | 64K | Text | 20 RPM |
| <a href="https://freellm.net/models/cohere/command-a-111b" target="_blank" rel="noopener"><code>command-a-111b</code></a> | 256K | 8K | Text | 20 RPM |

<sub>+ 5 autres modèles → <a href="https://freellm.net/providers/cohere" target="_blank" rel="noopener">Tout voir sur freellm.net</a></sub>

<a id="aion-labs"></a>

### <img src="assets/logos/aion-labs.png" width="24" height="24" align="absmiddle" alt="" /> <a href="https://freellm.net/providers/aion-labs" target="_blank" rel="noopener">Aion Labs</a>

Aion 2.0 — daily token allowance, 131K context, no credit card.

Base URL: `https://api.aionlabs.ai/v1` · <strong><a href="https://www.aionlabs.ai/app/api-keys/" target="_blank" rel="noopener">Obtenir la clé →</a></strong>

| Model ID | Context | Max Output | Modality | Rate Limit |
| :--- | :---: | :---: | :--- | :--- |
| <a href="https://freellm.net/models/aion-labs/aion-labs-aion-3-0-mini" target="_blank" rel="noopener"><code>aion-labs/aion-3.0-mini</code></a> | 128K | 32K | Text, Reason | 15 RPM, 20K TPD |
| <a href="https://freellm.net/models/aion-labs/aion-labs-aion-3-0" target="_blank" rel="noopener"><code>aion-labs/aion-3.0</code></a> | 128K | 32K | Text, Reason | 15 RPM, 20K TPD |
| <a href="https://freellm.net/models/aion-labs/aion-labs-aion-2-0" target="_blank" rel="noopener"><code>aion-labs/aion-2.0</code></a> | 128K | 32K | Text, Reason | 15 RPM, 20K TPD |
| <a href="https://freellm.net/models/aion-labs/aion-labs-aion-rp-llama-3-1-8b" target="_blank" rel="noopener"><code>aion-labs/aion-rp-llama-3.1-8b</code></a> | 32K | 32K | Text | 15 RPM, 20K TPD |

<a id="z-ai-zhipu-ai"></a>

### <img src="assets/logos/z-ai-zhipu-ai.png" width="24" height="24" align="absmiddle" alt="" /> <a href="https://freellm.net/providers/z-ai-zhipu-ai" target="_blank" rel="noopener">Z AI (Zhipu AI)</a>

Z AI (Zhipu BigModel) — Free GLM-4.7-Flash (200K) &amp; GLM-4.6V-Flash vision API; GLM-5.3 hosted free on partner clouds.

Base URL: `https://open.bigmodel.cn/api/paas/v4` · <strong><a href="https://open.bigmodel.cn/usercenter/apikeys" target="_blank" rel="noopener">Obtenir la clé →</a></strong>

| Model ID | Context | Max Output | Modality | Rate Limit |
| :--- | :---: | :---: | :--- | :--- |
| <a href="https://freellm.net/models/z-ai-zhipu-ai/glm-4-7-flash" target="_blank" rel="noopener"><code>glm-4.7-flash</code></a> | 200K | 128K | Text, Reason | 1 concurrent request |
| <a href="https://freellm.net/models/z-ai-zhipu-ai/glm-4-6v-flash" target="_blank" rel="noopener"><code>glm-4.6v-flash</code></a> | 128K | 32K | Text, Img, Vid | 1 concurrent request |
| <a href="https://freellm.net/models/z-ai-zhipu-ai/glm-4-5-flash" target="_blank" rel="noopener"><code>glm-4.5-flash</code></a> | 128K | 96K | Text, Reason | 1 concurrent request |
| <a href="https://freellm.net/models/z-ai-zhipu-ai/glm-4-5-air" target="_blank" rel="noopener"><code>glm-4.5-air</code></a> | 131K | 98K | Text, Reason | - |

> **Fournisseurs d'inférence** — Plateformes tierces hébergeant des modèles open-weight et multi-laboratoires.

<a id="nvidia-nim"></a>

### <img src="assets/logos/nvidia-nim.png" width="24" height="24" align="absmiddle" alt="" /> <a href="https://freellm.net/providers/nvidia-nim" target="_blank" rel="noopener">NVIDIA NIM</a>

100+ open models from NVIDIA — no credit card, 40 RPM.

Base URL: `https://integrate.api.nvidia.com/v1` · <strong><a href="https://build.nvidia.com/settings/api-keys" target="_blank" rel="noopener">Obtenir la clé →</a></strong>

| Model ID | Context | Max Output | Modality | Rate Limit |
| :--- | :---: | :---: | :--- | :--- |
| <a href="https://freellm.net/models/nvidia-nim/z-ai-glm-5-3-flash" target="_blank" rel="noopener"><code>z-ai/glm-5.3-flash</code></a> | 1M | 943K | Text, Img, Vid, PDF | Up to 40 RPM |
| <a href="https://freellm.net/models/nvidia-nim/poolside-laguna-xs-2-1" target="_blank" rel="noopener"><code>poolside/laguna-xs-2.1</code></a> | 262K | 32K | Text, Reason | Up to 40 RPM |
| <a href="https://freellm.net/models/nvidia-nim/moonshotai-kimi-k3-1-pro" target="_blank" rel="noopener"><code>moonshotai/kimi-k3.1-pro</code></a> | 1M | 943K | Text, Img, Vid | Up to 40 RPM |
| <a href="https://freellm.net/models/nvidia-nim/nvidia-nemotron-3-5-embed-1b" target="_blank" rel="noopener"><code>nvidia/nemotron-3.5-embed-1b</code></a> | 131K | 8K | Embed | Up to 40 RPM |
| <a href="https://freellm.net/models/nvidia-nim/nvidia-llama-nemotron-embed-vl-1b-v2" target="_blank" rel="noopener"><code>nvidia/llama-nemotron-embed-vl-1b-v2</code></a> | 131K | 8K | Text, Img, Embed | Up to 40 RPM |

<sub>+ 34 autres modèles → <a href="https://freellm.net/providers/nvidia-nim" target="_blank" rel="noopener">Tout voir sur freellm.net</a></sub>

<a id="modelscope"></a>

### <img src="assets/logos/modelscope.png" width="24" height="24" align="absmiddle" alt="" /> <a href="https://freellm.net/providers/modelscope" target="_blank" rel="noopener">ModelScope</a>

Alibaba ModelScope (CN .cn / Global .ai) — Qwen3.5, DeepSeek at 2,000 RPD free.

- **Global:** `https://api-inference.modelscope.ai/v1` · <strong><a href="https://modelscope.ai/my/myaccesstoken" target="_blank" rel="noopener">Obtenir la clé →</a></strong>
- **CN:** `https://api-inference.modelscope.cn/v1` · <strong><a href="https://modelscope.cn/my/myaccesstoken" target="_blank" rel="noopener">Obtenir la clé →</a></strong>

| Model ID | Context | Max Output | Modality | Rate Limit |
| :--- | :---: | :---: | :--- | :--- |
| <a href="https://freellm.net/models/modelscope/deepseek-ai-deepseek-v4-1-flash" target="_blank" rel="noopener"><code>deepseek-ai/DeepSeek-V4.1-Flash</code></a> | 8K | 4K | Text | - |
| <a href="https://freellm.net/models/modelscope/nex-agi-nex-n2-5-mini" target="_blank" rel="noopener"><code>nex-agi/Nex-N2.5-mini</code></a> | 8K | 4K | Text | - |
| <a href="https://freellm.net/models/modelscope/nex-agi-nex-n2-5-pro" target="_blank" rel="noopener"><code>nex-agi/Nex-N2.5-Pro</code></a> | 8K | 4K | Text | - |
| <a href="https://freellm.net/models/modelscope/qwen-qwen3-8-flash-next" target="_blank" rel="noopener"><code>Qwen/Qwen3.8-Flash-Next</code></a> | 8K | 4K | Text | - |
| <a href="https://freellm.net/models/modelscope/early-access-ea-29b-a4b" target="_blank" rel="noopener"><code>early-access/EA-29B-A4B</code></a> | 8K | 4K | Text | - |

<sub>+ 30 autres modèles → <a href="https://freellm.net/providers/modelscope" target="_blank" rel="noopener">Tout voir sur freellm.net</a></sub>

<a id="openrouter"></a>

### <img src="assets/logos/openrouter.png" width="24" height="24" align="absmiddle" alt="" /> <a href="https://freellm.net/providers/openrouter" target="_blank" rel="noopener">OpenRouter</a>

Single API key for 300+ models from every major lab. 50 RPD free; one-time $10 lifetime credit unlocks 1,000 RPD.

Base URL: `https://openrouter.ai/api/v1` · <strong><a href="https://openrouter.ai/workspaces/default/keys" target="_blank" rel="noopener">Obtenir la clé →</a></strong>

| Model ID | Context | Max Output | Modality | Rate Limit |
| :--- | :---: | :---: | :--- | :--- |
| <a href="https://freellm.net/models/openrouter/stealth-crouton-alpha" target="_blank" rel="noopener"><code>stealth/crouton-alpha</code></a> | 1M | 943K | Text, Img, Aud, Vid, PDF | See provider |
| <a href="https://freellm.net/models/openrouter/nvidia-nemotron-3-5-super-vl" target="_blank" rel="noopener"><code>nvidia/nemotron-3.5-super-vl:free</code></a> | 1M | 131K | Text, Img, Vid | See provider |
| <a href="https://freellm.net/models/openrouter/particle-ai-particle-1" target="_blank" rel="noopener"><code>particle-ai/particle-1:free</code></a> | 1M | 943K | Text, Img | See provider |
| <a href="https://freellm.net/models/openrouter/dots-studio-dots-3-note-preview" target="_blank" rel="noopener"><code>dots-studio/dots-3-note-preview:free</code></a> | 512K | 460K | Text, Img | See provider |
| <a href="https://freellm.net/models/openrouter/stealth-tinsel-alpha" target="_blank" rel="noopener"><code>stealth/tinsel-alpha</code></a> | 1M | 943K | Text, Img, Aud, Vid, PDF | See provider |

<sub>+ 20 autres modèles → <a href="https://freellm.net/providers/openrouter" target="_blank" rel="noopener">Tout voir sur freellm.net</a></sub>

<a id="cloudflare-workers-ai"></a>

### <img src="assets/logos/cloudflare-workers-ai.png" width="24" height="24" align="absmiddle" alt="" /> <a href="https://freellm.net/providers/cloudflare-workers-ai" target="_blank" rel="noopener">Cloudflare Workers AI</a>

Edge AI inference — 10,000 neurons/day free tier on open models.

Base URL: `https://api.cloudflare.com/client/v4/accounts/{account_id}/ai/run` · <strong><a href="https://dash.cloudflare.com/profile/api-tokens" target="_blank" rel="noopener">Obtenir la clé →</a></strong>

| Model ID | Context | Max Output | Modality | Rate Limit |
| :--- | :---: | :---: | :--- | :--- |
| <a href="https://freellm.net/models/cloudflare-workers-ai/cf-thinkingmachines-inkling-2-small" target="_blank" rel="noopener"><code>@cf/thinkingmachines/inkling-2-small</code></a> | 8K | 4K | Text | - |
| <a href="https://freellm.net/models/cloudflare-workers-ai/cf-deepseek-ai-deepseek-v4-1-flash-1214" target="_blank" rel="noopener"><code>@cf/deepseek-ai/deepseek-v4.1-flash-1214</code></a> | 8K | 4K | Text | - |
| <a href="https://freellm.net/models/cloudflare-workers-ai/cf-zai-org-glm-5-3" target="_blank" rel="noopener"><code>@cf/zai-org/glm-5.3</code></a> | 8K | 4K | Text | - |
| <a href="https://freellm.net/models/cloudflare-workers-ai/cf-daily-co-phonellm-mini-alpha-2" target="_blank" rel="noopener"><code>@cf/daily-co/phonellm-mini-alpha-2</code></a> | 8K | 4K | Text | - |
| <a href="https://freellm.net/models/cloudflare-workers-ai/cf-qwen-qwen3-8-27b" target="_blank" rel="noopener"><code>@cf/qwen/qwen3.8-27b</code></a> | 8K | 4K | Text | - |

<sub>+ 19 autres modèles → <a href="https://freellm.net/providers/cloudflare-workers-ai" target="_blank" rel="noopener">Tout voir sur freellm.net</a></sub>

<a id="kilo-code"></a>

### <img src="assets/logos/kilo-code.png" width="24" height="24" align="absmiddle" alt="" /> <a href="https://freellm.net/providers/kilo-code" target="_blank" rel="noopener">Kilo Code</a>

Coding-optimized API gateway — routes to the best coding model.

Base URL: `https://api.kilo.ai/api/gateway` · <strong><a href="https://app.kilo.ai/profile" target="_blank" rel="noopener">Obtenir la clé →</a></strong>

| Model ID | Context | Max Output | Modality | Rate Limit |
| :--- | :---: | :---: | :--- | :--- |
| <a href="https://freellm.net/models/kilo-code/prime-intellect-intellect-4" target="_blank" rel="noopener"><code>prime-intellect/intellect-4:free</code></a> | 1M | 131K | Text, Reason | &#126;200 req/hr |
| <a href="https://freellm.net/models/kilo-code/upstage-solar-mini-4-5-free" target="_blank" rel="noopener"><code>upstage/solar-mini-4-5-free</code></a> | 524K | 131K | Text, Reason | &#126;200 req/hr |
| <a href="https://freellm.net/models/kilo-code/recursive-flint-v1-1" target="_blank" rel="noopener"><code>recursive/flint-v1.1:free</code></a> | 262K | 235K | Text, Reason | &#126;200 req/hr |
| <a href="https://freellm.net/models/kilo-code/scaledown-toolcall" target="_blank" rel="noopener"><code>scaledown/toolcall:free</code></a> | 1M | 900K | Text | &#126;200 req/hr |
| <a href="https://freellm.net/models/kilo-code/reflection-beam-contributor" target="_blank" rel="noopener"><code>reflection/beam-contributor</code></a> | 1M | 131K | Text, Reason | &#126;200 req/hr |

<sub>+ 19 autres modèles → <a href="https://freellm.net/providers/kilo-code" target="_blank" rel="noopener">Tout voir sur freellm.net</a></sub>

<a id="amd-radeon-cloud"></a>

### <img src="assets/logos/amd.png" width="24" height="24" align="absmiddle" alt="" /> <a href="https://freellm.net/providers/amd" target="_blank" rel="noopener">AMD Radeon Cloud</a>

AMD Radeon Cloud Token Factory (CN .cn) — daily free credits, no card.

Base URL: `https://developer.amd.com.cn/radeon/api/v1` · <strong><a href="https://developer.amd.com.cn/radeon/tokenfactory" target="_blank" rel="noopener">Obtenir la clé →</a></strong>

| Model ID | Context | Max Output | Modality | Rate Limit |
| :--- | :---: | :---: | :--- | :--- |
| <a href="https://freellm.net/models/amd/minicpm-v-4-7-1b" target="_blank" rel="noopener"><code>MiniCPM-V-4.7-1B</code></a> | 262K | 262K | Text, Img | 1 credit/day (5/day first 14 days), resets 00:00 Beijing time |
| <a href="https://freellm.net/models/amd/minicpm-v-4-7-35b-a3b" target="_blank" rel="noopener"><code>MiniCPM-V-4.7-35B-A3B</code></a> | 262K | 262K | Text, Img | 1 credit/day (5/day first 14 days), resets 00:00 Beijing time |
| <a href="https://freellm.net/models/amd/muse-glimmer-1-5-30b" target="_blank" rel="noopener"><code>Muse-Glimmer-1.5-30B</code></a> | 262K | 65K | Text, Img | 1 credit/day (5/day first 14 days), resets 00:00 Beijing time |
| <a href="https://freellm.net/models/amd/rocm-handbook-27b" target="_blank" rel="noopener"><code>ROCm-Handbook-27B</code></a> | 262K | 65K | Text, Img | 1 credit/day (5/day first 14 days), resets 00:00 Beijing time |
| <a href="https://freellm.net/models/amd/qwen3-embedding-8b" target="_blank" rel="noopener"><code>Qwen3-Embedding-8B</code></a> | 32K | — | Embed | 1 credit/day (5/day first 14 days), resets 00:00 Beijing time |

<sub>+ 10 autres modèles → <a href="https://freellm.net/providers/amd" target="_blank" rel="noopener">Tout voir sur freellm.net</a></sub>

<a id="mistral-ai"></a>

### <img src="assets/logos/mistral-ai.png" width="24" height="24" align="absmiddle" alt="" /> <a href="https://freellm.net/providers/mistral-ai" target="_blank" rel="noopener">Mistral AI</a>

Monthly API credits — $10 observed on a Free account; metered pricing applies.

Base URL: `https://api.mistral.ai/v1` · <strong><a href="https://console.mistral.ai/api-keys" target="_blank" rel="noopener">Obtenir la clé →</a></strong>

| Model ID | Context | Max Output | Modality | Rate Limit |
| :--- | :---: | :---: | :--- | :--- |
| <a href="https://freellm.net/models/mistral-ai/codestral" target="_blank" rel="noopener"><code>codestral</code></a> | 128K | 131K | Text | &#126;1 RPS, 500K TPM |
| <a href="https://freellm.net/models/mistral-ai/mistral-medium-3-5-128b" target="_blank" rel="noopener"><code>mistral-medium-3-5-128b</code></a> | 256K | 131K | Text, Img, PDF | &#126;1 RPS, 500K TPM |
| <a href="https://freellm.net/models/mistral-ai/mistral-small-4" target="_blank" rel="noopener"><code>mistral-small-4</code></a> | 256K | 131K | Text | &#126;1 RPS, 500K TPM |
| <a href="https://freellm.net/models/mistral-ai/mistral-large-3" target="_blank" rel="noopener"><code>mistral-large-3</code></a> | 256K | 131K | Text, PDF | &#126;1 RPS, 500K TPM |
| <a href="https://freellm.net/models/mistral-ai/ministral-3-8b" target="_blank" rel="noopener"><code>ministral-3-8b</code></a> | 256K | 131K | Text | &#126;1 RPS, 500K TPM |

<sub>+ 5 autres modèles → <a href="https://freellm.net/providers/mistral-ai" target="_blank" rel="noopener">Tout voir sur freellm.net</a></sub>

<a id="opencode-zen"></a>

### <img src="assets/logos/opencode.png" width="24" height="24" align="absmiddle" alt="" /> <a href="https://freellm.net/providers/opencode" target="_blank" rel="noopener">OpenCode Zen</a>

OpenCode Zen provides no-card API access to coding and reasoning models for terminal-first AI workflows.

Base URL: `https://opencode.ai/zen/v1` · <strong><a href="https://opencode.ai/auth" target="_blank" rel="noopener">Obtenir la clé →</a></strong>

| Model ID | Context | Max Output | Modality | Rate Limit |
| :--- | :---: | :---: | :--- | :--- |
| <a href="https://freellm.net/models/opencode/crux-alpha-free" target="_blank" rel="noopener"><code>crux-alpha-free</code></a> | 1M | — | Text | See provider |
| <a href="https://freellm.net/models/opencode/flint-v1-1-free" target="_blank" rel="noopener"><code>flint-v1.1-free</code></a> | 262K | — | Text | See provider |
| <a href="https://freellm.net/models/opencode/muse-ember-1-1-free" target="_blank" rel="noopener"><code>muse-ember-1.1-free</code></a> | 1M | — | Text | See provider |
| <a href="https://freellm.net/models/opencode/mimo-v2-6-flash-free" target="_blank" rel="noopener"><code>mimo-v2.6-flash-free</code></a> | 200K | — | Text | See provider |
| <a href="https://freellm.net/models/opencode/deepseek-v4-1-flash-free" target="_blank" rel="noopener"><code>deepseek-v4.1-flash-free</code></a> | 200K | — | Text | See provider |

<sub>+ 5 autres modèles → <a href="https://freellm.net/providers/opencode" target="_blank" rel="noopener">Tout voir sur freellm.net</a></sub>

<a id="adaption-labs"></a>

### <img src="assets/logos/adaption-labs.png" width="24" height="24" align="absmiddle" alt="" /> <a href="https://freellm.net/providers/adaption-labs" target="_blank" rel="noopener">Adaption Labs</a>

1,000+ never-expiring free welcome credits (no card) for DeepSeek V4.1, GLM-5.3, Qwen4, Gemma 4 &amp; SEA-LION.

Base URL: `https://api.prod.adaptionlabs.ai/api/v1` · <strong><a href="https://adaptionlabs.ai" target="_blank" rel="noopener">Obtenir la clé →</a></strong>

| Model ID | Context | Max Output | Modality | Rate Limit |
| :--- | :---: | :---: | :--- | :--- |
| <a href="https://freellm.net/models/adaption-labs/gemma-4-26b-a4b-it" target="_blank" rel="noopener"><code>gemma-4-26b-a4b-it</code></a> | 256K | 32K | Text, Img | 25 RPM, 250K TPM (never-expiring free credits) |
| <a href="https://freellm.net/models/adaption-labs/gemma-4-31b-it" target="_blank" rel="noopener"><code>gemma-4-31b-it</code></a> | 256K | 32K | Text, Img | 25 RPM, 250K TPM (never-expiring free credits) |
| <a href="https://freellm.net/models/adaption-labs/glm-5-3-flash" target="_blank" rel="noopener"><code>glm-5.3-flash</code></a> | 1M | 131K | Text, Img | 25 RPM, 250K TPM (never-expiring free credits) |
| <a href="https://freellm.net/models/adaption-labs/glm-5-2" target="_blank" rel="noopener"><code>glm-5.2</code></a> | 786K | 131K | Text, Reason | 25 RPM, 250K TPM (never-expiring free credits) |
| <a href="https://freellm.net/models/adaption-labs/qwen3-5-397b" target="_blank" rel="noopener"><code>qwen3.5-397b</code></a> | 131K | 65K | Text, Img | 25 RPM, 250K TPM (never-expiring free credits) |

<sub>+ 4 autres modèles → <a href="https://freellm.net/providers/adaption-labs" target="_blank" rel="noopener">Tout voir sur freellm.net</a></sub>

<a id="groq"></a>

### <img src="assets/logos/groq.png" width="24" height="24" align="absmiddle" alt="" /> <a href="https://freellm.net/providers/groq" target="_blank" rel="noopener">Groq</a>

World's fastest LLM inference — ultra-low latency, free tier.

Base URL: `https://api.groq.com/openai/v1` · <strong><a href="https://console.groq.com/keys" target="_blank" rel="noopener">Obtenir la clé →</a></strong>

| Model ID | Context | Max Output | Modality | Rate Limit |
| :--- | :---: | :---: | :--- | :--- |
| <a href="https://freellm.net/models/groq/openai-gpt-oss-20b-2" target="_blank" rel="noopener"><code>openai/gpt-oss-20b</code></a> | 131K | 65K | Text, Reason | 30 RPM, 1,000 RPD, 8,000 TPM, 200,000 TPD |
| <a href="https://freellm.net/models/groq/openai-gpt-oss-safeguard-20b-2" target="_blank" rel="noopener"><code>openai/gpt-oss-safeguard-20b</code></a> | 131K | 65K | Text, Reason | 3 RPM, 1,000 RPD, 2,000 TPM, 200,000 TPD |
| <a href="https://freellm.net/models/groq/openai-gpt-oss-120b-2" target="_blank" rel="noopener"><code>openai/gpt-oss-120b</code></a> | 131K | 65K | Text, Reason | 30 RPM, 1,000 RPD, 8,000 TPM, 200,000 TPD |
| <a href="https://freellm.net/models/groq/meta-llama-llama-prompt-guard-2-22m" target="_blank" rel="noopener"><code>meta-llama/llama-prompt-guard-2-22m</code></a> | 8K | 4K | Text | - |
| <a href="https://freellm.net/models/groq/meta-llama-llama-prompt-guard-2-86m" target="_blank" rel="noopener"><code>meta-llama/llama-prompt-guard-2-86m</code></a> | 8K | 4K | Text | - |

<sub>+ 4 autres modèles → <a href="https://freellm.net/providers/groq" target="_blank" rel="noopener">Tout voir sur freellm.net</a></sub>

<a id="ovhcloud-ai-endpoints"></a>

### <img src="assets/logos/ovhcloud-ai-endpoints.png" width="24" height="24" align="absmiddle" alt="" /> <a href="https://freellm.net/providers/ovhcloud-ai-endpoints" target="_blank" rel="noopener">OVHcloud AI Endpoints</a>

EU-hosted free LLM APIs — GDPR compliant, no registration for anonymous tier.

Base URL: `https://oai.endpoints.kepler.ai.cloud.ovh.net/v1` · <strong><a href="https://www.ovhcloud.com/en/public-cloud/ai-endpoints/catalog/" target="_blank" rel="noopener">Obtenir la clé →</a></strong>

| Model ID | Context | Max Output | Modality | Rate Limit |
| :--- | :---: | :---: | :--- | :--- |
| <a href="https://freellm.net/models/ovhcloud-ai-endpoints/qwen3-8-27b" target="_blank" rel="noopener"><code>qwen3.8-27b</code></a> | 262K | 32K | Text, Img, Vid | 2 RPM (anonymous) |
| <a href="https://freellm.net/models/ovhcloud-ai-endpoints/qwen3-6-27b" target="_blank" rel="noopener"><code>qwen3.6-27b</code></a> | 262K | 32K | Text, Img, Vid | 2 RPM (anonymous) |
| <a href="https://freellm.net/models/ovhcloud-ai-endpoints/qwen3-5-9b" target="_blank" rel="noopener"><code>qwen3.5-9b</code></a> | 262K | 8K | Text, Img, Vid | 2 RPM (anonymous) |
| <a href="https://freellm.net/models/ovhcloud-ai-endpoints/qwen3-5-397b-a17b" target="_blank" rel="noopener"><code>qwen3.5-397b-a17b</code></a> | 262K | 32K | Text, Img, Vid | 2 RPM (anonymous) |
| <a href="https://freellm.net/models/ovhcloud-ai-endpoints/gpt-oss-120b" target="_blank" rel="noopener"><code>gpt-oss-120b</code></a> | 131K | 32K | Text, Reason | 2 RPM (anonymous) |

<sub>+ 3 autres modèles → <a href="https://freellm.net/providers/ovhcloud-ai-endpoints" target="_blank" rel="noopener">Tout voir sur freellm.net</a></sub>

<a id="agnes-ai"></a>

### <img src="assets/logos/agnes-ai.png" width="24" height="24" align="absmiddle" alt="" /> <a href="https://freellm.net/providers/agnes-ai" target="_blank" rel="noopener">Agnes AI</a>

Advanced multimodal models by Sapiens AI for agentic, visual, and creative applications.

Base URL: `https://apihub.agnes-ai.com/v1` · <strong><a href="https://platform.agnes-ai.com/settings/apiKeys" target="_blank" rel="noopener">Obtenir la clé →</a></strong>

| Model ID | Context | Max Output | Modality | Rate Limit |
| :--- | :---: | :---: | :--- | :--- |
| <a href="https://freellm.net/models/agnes-ai/agnes-3-1-flash" target="_blank" rel="noopener"><code>agnes-3.1-flash</code></a> | 256K | 64K | Text | Dynamic (30 RPM) |
| <a href="https://freellm.net/models/agnes-ai/agnes-video-2-5-flash" target="_blank" rel="noopener"><code>agnes-video-2.5-flash</code></a> | 4K | 4K | Vid | 2 RPM |
| <a href="https://freellm.net/models/agnes-ai/agnes-3-0-flash" target="_blank" rel="noopener"><code>agnes-3.0-flash</code></a> | 256K | 64K | Text, Img | Dynamic (30 RPM) |
| <a href="https://freellm.net/models/agnes-ai/agnes-2-5-flash" target="_blank" rel="noopener"><code>agnes-2.5-flash</code></a> | 256K | 64K | Text, Img | Dynamic (30 RPM) |
| <a href="https://freellm.net/models/agnes-ai/agnes-image-2-1-flash" target="_blank" rel="noopener"><code>agnes-image-2.1-flash</code></a> | 4K | 4K | Img | 30 RPM (1K) |

<sub>+ 2 autres modèles → <a href="https://freellm.net/providers/agnes-ai" target="_blank" rel="noopener">Tout voir sur freellm.net</a></sub>

<a id="gonka-broker"></a>

### <img src="assets/logos/gonka-broker.png" width="24" height="24" align="absmiddle" alt="" /> <a href="https://freellm.net/providers/gonka-broker" target="_blank" rel="noopener">Gonka Broker</a>

Base URL: `https://proxy.gonkabroker.com/v1` · <strong><a href="https://app.gonkabroker.com/signup" target="_blank" rel="noopener">Obtenir la clé →</a></strong>

| Model ID | Context | Max Output | Modality | Rate Limit |
| :--- | :---: | :---: | :--- | :--- |
| <a href="https://freellm.net/models/gonka-broker/zai-org-glm-5-3-flash" target="_blank" rel="noopener"><code>zai-org/GLM-5.3-Flash</code></a> | 400K | 16K | Text, Img, Vid, PDF | &#126;1M tokens/mo (shared, varies by model) |
| <a href="https://freellm.net/models/gonka-broker/deepseek-ai-deepseek-v4-flash-0731" target="_blank" rel="noopener"><code>deepseek-ai/DeepSeek-V4-Flash-0731</code></a> | 400K | 16K | Text, Reason | &#126;1M tokens/mo (shared, varies by model) |
| <a href="https://freellm.net/models/gonka-broker/minimaxai-minimax-m2-7" target="_blank" rel="noopener"><code>MiniMaxAI/MiniMax-M2.7</code></a> | 200K | 16K | Text, Reason | &#126;1M tokens/mo (shared, varies by model) |
| <a href="https://freellm.net/models/gonka-broker/baai-bge-m3" target="_blank" rel="noopener"><code>BAAI/bge-m3</code></a> | 8K | — | Text | &#126;1M tokens/mo (shared, varies by model) |

<a id="llm7io"></a>

### <img src="assets/logos/llm7-io.png" width="24" height="24" align="absmiddle" alt="" /> <a href="https://freellm.net/providers/llm7-io" target="_blank" rel="noopener">LLM7.io</a>

Free OpenAI-compatible API — gpt-oss, Gemma 4 &amp; Mistral Nemo turbo tier (no card).

Base URL: `https://api.llm7.io/v1` · <strong><a href="https://token.llm7.io" target="_blank" rel="noopener">Obtenir la clé →</a></strong>

| Model ID | Context | Max Output | Modality | Rate Limit |
| :--- | :---: | :---: | :--- | :--- |
| <a href="https://freellm.net/models/llm7-io/gemma4-31b" target="_blank" rel="noopener"><code>gemma4:31b</code></a> | 262K | 32K | Text, Img | - |
| <a href="https://freellm.net/models/llm7-io/gpt-oss-20b" target="_blank" rel="noopener"><code>gpt-oss:20b</code></a> | 128K | 131K | Text, Reason | Not published |
| <a href="https://freellm.net/models/llm7-io/mistral-nemo-instruct-2407" target="_blank" rel="noopener"><code>mistral-Nemo-Instruct-2407</code></a> | 128K | 128K | Text | Not published |

<a id="chutesai"></a>

### <img src="assets/logos/chutes-ai.png" width="24" height="24" align="absmiddle" alt="" /> <a href="https://freellm.net/providers/chutes-ai" target="_blank" rel="noopener">Chutes.ai</a>

Community-powered AI — DeepSeek-R1 and Llama 3.1 70B, no card.

Base URL: `https://llm.chutes.ai/v1` · <strong><a href="https://chutes.ai/" target="_blank" rel="noopener">Obtenir la clé →</a></strong>

| Model ID | Context | Max Output | Modality | Rate Limit |
| :--- | :---: | :---: | :--- | :--- |
| <a href="https://freellm.net/models/chutes-ai/deepseek-ai-deepseek-r1" target="_blank" rel="noopener"><code>deepseek-ai/DeepSeek-R1</code></a> | 131K | 32K | Text, Reason | Community-powered, no hard cap |
| <a href="https://freellm.net/models/chutes-ai/meta-llama-meta-llama-3-1-70b-instruct" target="_blank" rel="noopener"><code>meta-llama/Meta-Llama-3.1-70B-Instruct</code></a> | 131K | 8K | Text | Community-powered, no hard cap |

<a id="glhfchat"></a>

### <a href="https://freellm.net/providers/glhf-chat" target="_blank" rel="noopener">Glhf.chat</a>

Unlimited free inference — Llama 3.1 70B and Mixtral 8x7B.

Base URL: `https://glhf.chat/api/openai/v1` · <strong><a href="https://glhf.chat/" target="_blank" rel="noopener">Obtenir la clé →</a></strong>

| Model ID | Context | Max Output | Modality | Rate Limit |
| :--- | :---: | :---: | :--- | :--- |
| <a href="https://freellm.net/models/glhf-chat/meta-llama-meta-llama-3-1-70b-instruct-2" target="_blank" rel="noopener"><code>meta-llama/Meta-Llama-3.1-70B-Instruct</code></a> | 131K | 8K | Text | Unlimited for free models |
| <a href="https://freellm.net/models/glhf-chat/mistralai-mixtral-8x7b-instruct-v0-1" target="_blank" rel="noopener"><code>mistralai/Mixtral-8x7B-Instruct-v0.1</code></a> | 32K | 32K | Text | Unlimited for free models |

<a id="siliconflow"></a>

### <img src="assets/logos/siliconflow.png" width="24" height="24" align="absmiddle" alt="" /> <a href="https://freellm.net/providers/siliconflow" target="_blank" rel="noopener">SiliconFlow</a>

SiliconFlow (CN .cn / Global .com) — Qwen, DeepSeek &amp; BGE at up to 1,000 RPM.

- **Global:** `https://api.siliconflow.com/v1` · <strong><a href="https://cloud.siliconflow.com/account/ak" target="_blank" rel="noopener">Obtenir la clé →</a></strong>
- **CN:** `https://api.siliconflow.cn/v1` · <strong><a href="https://cloud.siliconflow.cn/account/ak" target="_blank" rel="noopener">Obtenir la clé →</a></strong>

| Model ID | Context | Max Output | Modality | Rate Limit |
| :--- | :---: | :---: | :--- | :--- |
| <a href="https://freellm.net/models/siliconflow/tencent-hunyuan-mt-7b" target="_blank" rel="noopener"><code>tencent/Hunyuan-MT-7B</code></a> | — | — | Text | - |
| <a href="https://freellm.net/models/siliconflow/xingchenagi-xing4-0-29b" target="_blank" rel="noopener"><code>XingChenAGI/Xing4.0-29B</code></a> | — | — | Text | - |
<!-- END_PROVIDER_DETAILS -->

---

## Configuration en un clic

Fini d'éditer des fichiers de configuration à la main ou de changer vos clés API gratuites à chaque erreur `429` de vos coding agents.

**Desktop (recommandé — 1 clic + bascule auto) :** **<a href="https://openlapwing.org" target="_blank" rel="noopener">OpenLapwing</a>** (<a href="https://github.com/open-free-llm-api/openlapwing/blob/main/docs/i18n/README.fr.md" target="_blank" rel="noopener">GitHub</a>) regroupe toutes vos clés gratuites derrière un endpoint local (`127.0.0.1:8399`) avec bascule automatique sur `429`, traduction inter-protocoles sans perte et intégration en 1 clic pour **Claude Code, Codex, OpenCode, Pi, Antigravity CLI, Hermes & OpenClaw**.

<p align="center">
  <a href="https://github.com/open-free-llm-api/openlapwing/blob/main/docs/i18n/README.fr.md" target="_blank" rel="noopener">
    <img src="https://raw.githubusercontent.com/open-free-llm-api/openlapwing/main/assets/screenshots/overview-en.png" width="680" alt="Tableau de bord OpenLapwing — configuration en un clic et bascule automatique 429" />
  </a>
</p>

<p align="center">
  <a href="https://github.com/open-free-llm-api/openlapwing/releases/latest" target="_blank" rel="noopener"><strong>Télécharger (macOS / Windows / Linux)</strong></a> ·
  <a href="https://openlapwing.org" target="_blank" rel="noopener">openlapwing.org</a> ·
  <a href="https://github.com/open-free-llm-api/openlapwing/blob/main/docs/i18n/README.fr.md" target="_blank" rel="noopener">GitHub</a>
  <br />
  <sub>MIT · SQLite local · API officielles uniquement · Sans proxy cloud</sub>
</p>

**Configuration manuelle :** Copiez des extraits depuis <a href="./code-examples" target="_blank" rel="noopener"><code>code-examples/</code></a> ou générez la vôtre sur **<a href="https://freellm.net/config/" target="_blank" rel="noopener">freellm.net/config/</a>** (Cursor, Claude Code, Codex, Aider, Cline, Open WebUI…).

---

## Contribuer

Vous connaissez une offre gratuite manquante ou une limite obsolète ? Consultez <a href="./CONTRIBUTING.md" target="_blank" rel="noopener">CONTRIBUTING.md</a> et ouvrez une <a href="https://github.com/open-free-llm-api/awesome-freellm-apis/issues" target="_blank" rel="noopener">issue</a> ou une PR.

<sub>Vous préférez du 100 % local auto-hébergé hors ligne ? Essayez <a href="https://ollama.com" target="_blank" rel="noopener">Ollama</a>, <a href="https://lmstudio.ai" target="_blank" rel="noopener">LM Studio</a> ou <a href="https://github.com/ggerganov/llama.cpp" target="_blank" rel="noopener">llama.cpp</a>.</sub>

## Liens

- 🌐 **Site en ligne** : <a href="https://freellm.net" target="_blank" rel="noopener">freellm.net</a> — recherche, comparaison, playground, configurateur
- 🔑 **Répertoire de clés API** : <a href="https://freellm.net/free-llm-api-keys" target="_blank" rel="noopener">freellm.net/free-llm-api-keys</a>
- ⚙️ **Configurateur** : <a href="https://freellm.net/config/" target="_blank" rel="noopener">freellm.net/config/</a>
- 🎮 **Playground** : <a href="https://freellm.net/playground" target="_blank" rel="noopener">freellm.net/playground</a>
- 📊 **Comparateur** : <a href="https://freellm.net/compare" target="_blank" rel="noopener">freellm.net/compare</a>
- ⚡ **OpenLapwing** : <a href="https://openlapwing.org/" target="_blank" rel="noopener">openlapwing.org</a> — passerelle IA locale & configuration en 1 clic avec bascule 429
- 🐍 **Paquet Python** : <a href="https://github.com/open-free-llm-api/free-llm-models-python" target="_blank" rel="noopener">free-llm-models</a>

## Star History

<a href="https://www.star-history.com/#open-free-llm-api/awesome-freellm-apis&Date" target="_blank" rel="noopener">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=open-free-llm-api/awesome-freellm-apis&type=Date&theme=dark" />
    <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/svg?repos=open-free-llm-api/awesome-freellm-apis&type=Date" />
    <img alt="Star History Chart" src="https://api.star-history.com/svg?repos=open-free-llm-api/awesome-freellm-apis&type=Date" width="100%" />
  </picture>
</a>

<p align="center"><sub>&#126;79K vues GitHub/mois (&#126;39K développeurs) · &#126;7K stars · <a href="https://freellm.net/submit" target="_blank" rel="noopener">Devenir sponsor →</a></sub></p>

## Licence

MIT © <a href="https://github.com/open-free-llm-api" target="_blank" rel="noopener">open-free-llm-api</a>

---

<p align="center">
  <sub>Dernière mise à jour : <!-- AUTO_LAST_UPDATED -->
2027-01-02
<!-- END_AUTO_LAST_UPDATED --></sub>
</p>
