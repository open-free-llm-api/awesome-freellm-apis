#!/usr/bin/env python3
"""Send a small chat-completions request to a DeepSeek-compatible API."""

import json
import os
import sys
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit
from urllib.request import Request, urlopen


REQUEST_TIMEOUT_SECONDS = 30


def _response_content(body):
    try:
        payload = json.loads(body)
    except (UnicodeDecodeError, json.JSONDecodeError) as error:
        raise ValueError("API response was not valid JSON") from error

    if not isinstance(payload, dict):
        raise ValueError("API response must be a JSON object")

    api_error = payload.get("error")
    if api_error:
        if isinstance(api_error, dict):
            api_error = api_error.get("message", api_error)
        raise ValueError(f"API returned an error: {api_error}")

    choices = payload.get("choices")
    if not isinstance(choices, list) or not choices or not isinstance(choices[0], dict):
        raise ValueError("API response did not contain a chat completion")

    message = choices[0].get("message")
    content = message.get("content") if isinstance(message, dict) else None
    if not isinstance(content, str) or not content.strip():
        raise ValueError("API response did not contain message text")

    return content.strip()


def _http_error_detail(error):
    body = error.read(2048).decode("utf-8", errors="replace").strip()
    if not body:
        return str(error.reason)

    try:
        payload = json.loads(body)
    except json.JSONDecodeError:
        return body[:500]

    if isinstance(payload, dict):
        api_error = payload.get("error")
        if isinstance(api_error, dict):
            return str(api_error.get("message", api_error))[:500]
        if isinstance(api_error, str):
            return api_error[:500]
    return body[:500]


def main():
    base_url = os.environ.get("OPENAI_BASE_URL", "").strip().rstrip("/")
    api_key = os.environ.get("OPENAI_API_KEY", "").strip()
    model = os.environ.get("DEEPSEEK_MODEL", "").strip()
    missing = [
        name
        for name, value in (
            ("OPENAI_BASE_URL", base_url),
            ("OPENAI_API_KEY", api_key),
            ("DEEPSEEK_MODEL", model),
        )
        if not value
    ]
    if missing:
        print(f"Set the required environment variables: {', '.join(missing)}", file=sys.stderr)
        return 1

    try:
        parsed_url = urlsplit(base_url)
        valid_base_url = (
            parsed_url.scheme in ("http", "https")
            and parsed_url.hostname is not None
            and not parsed_url.query
            and not parsed_url.fragment
            and not any(character.isspace() for character in base_url)
        )
        _ = parsed_url.port
    except ValueError:
        valid_base_url = False

    if not valid_base_url:
        print("OPENAI_BASE_URL must be an HTTP(S) base URL.", file=sys.stderr)
        return 1

    request = Request(
        f"{base_url}/chat/completions",
        data=json.dumps(
            {
                "model": model,
                "messages": [
                    {
                        "role": "user",
                        "content": "Reply with a short message confirming this API is reachable.",
                    }
                ],
                "max_tokens": 32,
            }
        ).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "Accept": "application/json",
        },
        method="POST",
    )

    try:
        with urlopen(request, timeout=REQUEST_TIMEOUT_SECONDS) as response:
            content = _response_content(response.read())
    except HTTPError as error:
        print(f"API request failed (HTTP {error.code}): {_http_error_detail(error)}", file=sys.stderr)
        return 1
    except URLError as error:
        print(f"Network request failed: {error.reason}", file=sys.stderr)
        return 1
    except TimeoutError:
        print(f"API request timed out after {REQUEST_TIMEOUT_SECONDS} seconds.", file=sys.stderr)
        return 1
    except ValueError as error:
        print(f"Invalid API response: {error}", file=sys.stderr)
        return 1

    print(f"Smoke test passed for {model}.")
    print(content)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
