# DeepSeek API smoke test

Use the small script in this folder to check that a DeepSeek model is reachable through an OpenAI-compatible chat-completions API. It sends one short request and prints the response; it does not benchmark latency or evaluate model quality.

Choose a provider that lists OpenAI Chat Completions support in the [provider catalog](../README.md#best-free-models-by-provider), then set its base URL, API key, and the exact DeepSeek model ID shown in the catalog. For example, the current ModelScope listing uses `deepseek-ai/DeepSeek-V4.1-Flash`:

```bash
export OPENAI_BASE_URL="https://api-inference.modelscope.cn/v1"
export OPENAI_API_KEY="your-modelscope-key"
export DEEPSEEK_MODEL="deepseek-ai/DeepSeek-V4.1-Flash"
python3 code-examples/deepseek_smoke_test.py
```

Get a ModelScope key from [ModelScope access tokens](https://modelscope.cn/my/myaccesstoken). Other compatible providers may require a different endpoint, key, or model ID; find their endpoint and key links in the [Quick Reference](../README.md#quick-reference--base-urls--api-keys).

The request has a 30-second timeout. The script reports missing configuration, HTTP/API errors, and malformed responses on stderr with a non-zero exit status. Keep API keys in environment variables; do not commit them.
