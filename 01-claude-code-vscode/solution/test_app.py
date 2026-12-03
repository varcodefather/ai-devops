import json
import threading
import unittest
from http.server import ThreadingHTTPServer
from urllib.error import HTTPError
from urllib.request import urlopen

from app import AppHandler


class AppTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), AppHandler)
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
        cls.base_url = f"http://127.0.0.1:{cls.server.server_port}"

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.thread.join(timeout=2)

    def test_home_page_is_branded_html(self):
        with urlopen(self.base_url + "/", timeout=2) as response:
            body = response.read().decode("utf-8")
            self.assertEqual(response.status, 200)
            self.assertIn("text/html", response.headers.get("Content-Type", ""))
            self.assertIn("Northstar status", body)

    def test_healthz_returns_ok_json(self):
        with urlopen(self.base_url + "/healthz", timeout=2) as response:
            body = response.read().decode("utf-8")
            self.assertEqual(response.status, 200)
            self.assertTrue(
                response.headers.get("Content-Type", "").startswith("application/json")
            )
            self.assertEqual(json.loads(body), {"status": "ok"})

    def test_unknown_path_returns_404(self):
        with self.assertRaises(HTTPError) as raised:
            urlopen(self.base_url + "/missing", timeout=2)
        try:
            self.assertEqual(raised.exception.code, 404)
        finally:
            raised.exception.close()


if __name__ == "__main__":
    unittest.main()
