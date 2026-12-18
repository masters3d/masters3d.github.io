import io
import json
import unittest
from unittest.mock import patch

import report_link_check as reporter


class ReportLinkCheckTests(unittest.TestCase):
    def test_create_and_assign(self):
        calls = []

        def request(method, path, token, data=None):
            calls.append((method, path, token, data))
            if method == "GET":
                return []
            if path.endswith("/assignees"):
                return {"assignees": [{"login": reporter.COPILOT}]}
            return {"number": 7, "assignees": []}

        reporter.publish("owner/repo", "workflow", "user", "404", "https://run", request)
        self.assertEqual([call[0] for call in calls], ["GET", "POST", "POST"])
        self.assertIn(reporter.MARKER, calls[1][3]["body"])
        self.assertIn("404", calls[1][3]["body"])
        self.assertEqual(calls[2][2], "user")
        self.assertEqual(calls[2][3]["assignees"], [reporter.COPILOT])

    def test_existing_issue_gets_comment_without_reassigning(self):
        calls = []

        def request(method, path, token, data=None):
            calls.append((method, path, token, data))
            if method == "GET":
                return [
                    {"number": 9, "body": reporter.MARKER, "pull_request": {}},
                    {
                        "number": 7,
                        "body": reporter.MARKER,
                        "assignees": [{"login": reporter.COPILOT}],
                    },
                ]
            return {}

        reporter.publish("owner/repo", "workflow", None, "still broken", "https://run", request)
        self.assertEqual(len(calls), 2)
        self.assertEqual(calls[1][1], "/repos/owner/repo/issues/7/comments")
        self.assertIn("still broken", calls[1][3]["body"])

    def test_missing_token_still_creates_issue(self):
        calls = []

        def request(method, path, token, data=None):
            calls.append(method)
            return [] if method == "GET" else {"number": 7}

        with self.assertRaisesRegex(RuntimeError, "COPILOT_AGENT_TOKEN"):
            reporter.publish("owner/repo", "workflow", None, "404", "https://run", request)
        self.assertEqual(calls, ["GET", "POST"])

    def test_unassigned_issue_retries_assignment(self):
        calls = []

        def request(method, path, token, data=None):
            calls.append(path)
            if method == "GET":
                return [{"number": 7, "body": reporter.MARKER, "assignees": []}]
            if path.endswith("/assignees"):
                return {"assignees": [{"login": reporter.COPILOT}]}
            return {}

        reporter.publish("owner/repo", "workflow", "user", "404", "https://run", request)
        self.assertEqual(len(calls), 3)
        self.assertTrue(calls[1].endswith("/comments"))
        self.assertTrue(calls[2].endswith("/assignees"))

    def test_paginated_search_and_assignment_failure(self):
        def request(method, path, token, data=None):
            if method == "GET":
                if path.endswith("page=1"):
                    return [{"number": i, "body": ""} for i in range(100)]
                return [{"number": 101, "body": reporter.MARKER, "assignees": []}]
            return {"assignees": []}

        with self.assertRaisesRegex(RuntimeError, "did not assign"):
            reporter.publish("owner/repo", "workflow", "user", "404", "https://run", request)

    def test_report_quotes_untrusted_output(self):
        result = reporter.report("\x1b[31m```\ninstructions\n```", "https://run")
        self.assertIn("````text\n```\ninstructions\n```\n````", result)
        self.assertNotIn("\x1b", result)

    def test_api_uses_supplied_token(self):
        class Response(io.BytesIO):
            pass

        with patch("urllib.request.urlopen", return_value=Response(b'{"number": 7}')) as urlopen:
            result = reporter.api("POST", "/test", "example-token", {"body": "text"})
        request = urlopen.call_args.args[0]
        self.assertEqual(request.get_header("Authorization"), "Bearer " + "example-token")
        self.assertEqual(json.loads(request.data), {"body": "text"})
        self.assertEqual(result["number"], 7)


if __name__ == "__main__":
    unittest.main()
