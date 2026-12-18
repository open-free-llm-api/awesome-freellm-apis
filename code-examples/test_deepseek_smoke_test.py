import io
import json
import os
import unittest
from contextlib import redirect_stderr, redirect_stdout
from unittest.mock import MagicMock, patch
from urllib.error import HTTPError

import deepseek_smoke_test


class DeepSeekSmokeTestTests(unittest.TestCase):
    def setUp(self):
        self.environment = patch.dict(
            os.environ,
            {
                "OPENAI_BASE_URL": "https://api-inference.modelscope.cn/v1/",
                "OPENAI_API_KEY": "test-key",
                "DEEPSEEK_MODEL": "deepseek-ai/DeepSeek-V4.1-Flash",
            },
            clear=True,
        )
        self.environment.start()
        self.addCleanup(self.environment.stop)

    def test_posts_chat_completion_and_prints_response(self):
        response = MagicMock()
        response.__enter__.return_value = response
        response.read.return_value = b'{"choices":[{"message":{"content":"Reachable"}}]}'
        output = io.StringIO()

        with patch.object(deepseek_smoke_test, "urlopen", return_value=response) as urlopen:
            with redirect_stdout(output):
                result = deepseek_smoke_test.main()

        self.assertEqual(result, 0)
        request = urlopen.call_args.args[0]
        self.assertEqual(
            request.full_url,
            "https://api-inference.modelscope.cn/v1/chat/completions",
        )
        self.assertEqual(request.get_header("Authorization"), "Bearer test-key")
        self.assertEqual(json.loads(request.data)["model"], "deepseek-ai/DeepSeek-V4.1-Flash")
        self.assertIn("Reachable", output.getvalue())
        self.assertEqual(urlopen.call_args.kwargs["timeout"], 30)

    def test_reports_http_error_without_exposing_key(self):
        error = HTTPError(
            "https://example.test/v1/chat/completions",
            401,
            "Unauthorized",
            {},
            io.BytesIO(b'{"error":{"message":"invalid credentials"}}'),
        )
        errors = io.StringIO()

        with patch.object(deepseek_smoke_test, "urlopen", side_effect=error):
            with redirect_stderr(errors):
                result = deepseek_smoke_test.main()

        self.assertEqual(result, 1)
        self.assertIn("HTTP 401", errors.getvalue())
        self.assertIn("invalid credentials", errors.getvalue())
        self.assertNotIn("test-key", errors.getvalue())

    def test_missing_configuration_does_not_make_request(self):
        os.environ.pop("DEEPSEEK_MODEL")
        errors = io.StringIO()

        with patch.object(deepseek_smoke_test, "urlopen") as urlopen:
            with redirect_stderr(errors):
                result = deepseek_smoke_test.main()

        self.assertEqual(result, 1)
        self.assertIn("DEEPSEEK_MODEL", errors.getvalue())
        urlopen.assert_not_called()

    def test_invalid_base_url_does_not_make_request(self):
        os.environ["OPENAI_BASE_URL"] = "not-a-url"
        errors = io.StringIO()

        with patch.object(deepseek_smoke_test, "urlopen") as urlopen:
            with redirect_stderr(errors):
                result = deepseek_smoke_test.main()

        self.assertEqual(result, 1)
        self.assertIn("OPENAI_BASE_URL", errors.getvalue())
        urlopen.assert_not_called()

    def test_reports_api_error_in_success_status_response(self):
        response = MagicMock()
        response.__enter__.return_value = response
        response.read.return_value = b'{"error":{"message":"model unavailable"}}'
        errors = io.StringIO()

        with patch.object(deepseek_smoke_test, "urlopen", return_value=response):
            with redirect_stderr(errors):
                result = deepseek_smoke_test.main()

        self.assertEqual(result, 1)
        self.assertIn("model unavailable", errors.getvalue())


if __name__ == "__main__":
    unittest.main()
