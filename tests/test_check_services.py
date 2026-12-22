import sys
import unittest
from pathlib import Path
from unittest.mock import patch, MagicMock
from urllib.error import HTTPError, URLError

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from check_services import check


class CheckTests(unittest.TestCase):
    @patch("check_services.urlopen")
    def test_available(self, open_url):
        response = MagicMock()
        response.status = 200
        open_url.return_value.__enter__.return_value = response
        result = check("demo", "http://127.0.0.1:8082")
        self.assertTrue(result["ok"])
        self.assertEqual(result["status"], 200)
        self.assertGreaterEqual(result["latency_ms"], 0)

    @patch("check_services.urlopen")
    def test_http_failure(self, open_url):
        url = "http://127.0.0.1:8082/fail"
        open_url.side_effect = HTTPError(url, 503, "Unavailable", {}, None)
        result = check("demo", url)
        self.assertFalse(result["ok"])
        self.assertEqual(result["status"], 503)

    @patch("check_services.urlopen")
    def test_connection_failure(self, open_url):
        open_url.side_effect = URLError("Connection refused")
        result = check("demo", "http://127.0.0.1:8082", 1)
        self.assertFalse(result["ok"])
        self.assertIsNone(result["status"])


if __name__ == "__main__":
    unittest.main()
