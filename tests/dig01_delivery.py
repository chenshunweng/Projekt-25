"""DIG-01 local delivery acceptance test. Python 3 + Pillow.
Run python3 tests/dig01_delivery.py. Loopback only, synthetic JPEG, no payment.
This reference fixture cannot verify production storage or email delivery.
"""
from hashlib import sha256
from http.server import BaseHTTPRequestHandler, HTTPServer
from io import BytesIO
from secrets import token_urlsafe
from threading import Thread
from time import monotonic, sleep
from unittest import TestCase, main
from http.client import HTTPConnection

from PIL import Image

WEEK = 7 * 86400


def sample(color):
    data = BytesIO()
    Image.new("RGB", (2000, 3000), color).save(data, "JPEG")
    return data.getvalue()


class DeliveryTest(TestCase):
    def setUp(self):
        grants = self.grants = {}

        class Handler(BaseHTTPRequestHandler):
            def log_message(self, *args):
                pass  # Never log bearer URLs.

            def do_GET(self):
                expiry, body = grants.get(self.path, (0, b""))
                valid = monotonic() < expiry
                if not valid:
                    body = b""
                self.send_response(200 if valid else 404)
                self.send_header("Cache-Control", "private, no-store")
                self.send_header("Referrer-Policy", "no-referrer")
                self.send_header("Content-Length", str(len(body)))
                if valid:
                    self.send_header("Content-Type", "image/jpeg")
                    self.send_header("Content-Disposition", 'attachment; filename="print.jpg"')
                self.end_headers()
                self.wfile.write(body)

        self.server = HTTPServer(("127.0.0.1", 0), Handler)
        self.addCleanup(self.server.server_close)
        Thread(target=self.server.serve_forever, kwargs={"poll_interval": .02},
               daemon=True).start()
        self.addCleanup(self.server.shutdown)

    def issue(self, data, lifetime=WEEK):
        path = "/download/" + token_urlsafe(32)
        self.grants[path] = (monotonic() + lifetime, data)
        return path

    def request(self, path, expected=None):
        conn = HTTPConnection(*self.server.server_address, timeout=3)
        try:
            conn.request("GET", path)
            response = conn.getresponse()
            body = response.read()
            self.assertIn("no-store", response.getheader("Cache-Control"))
            if expected is None:
                self.assertEqual((response.status, len(body)), (404, 0))
                return
            self.assertEqual(response.status, 200)
            self.assertEqual(response.getheader("Content-Type"), "image/jpeg")
            self.assertEqual(sha256(body).digest(), sha256(expected).digest())
            with Image.open(BytesIO(body)) as img:
                img.load()
                self.assertEqual((img.format, img.size), ("JPEG", (2000, 3000)))
                self.assertFalse(img.getexif())
        finally:
            conn.close()

    def test_isolation_and_revocation(self):
        red, blue = sample("red"), sample("blue")
        first, second = self.issue(red), self.issue(blue)
        self.assertNotEqual(first, second)
        self.assertAlmostEqual(self.grants[first][0] - monotonic(), 604800, delta=2)
        self.request(first, red)
        for path in ("/", "/download/", first + "x", first + "/other.jpg"):
            self.request(path)
        del self.grants[first]
        self.request(first)
        self.request(second, blue)

    def test_expiry_and_reissue(self):
        data = sample("gray")
        path = self.issue(data, lifetime=1)
        self.request(path, data)
        sleep(1.1)
        self.request(path)
        self.request(self.issue(data), data)
        self.request(path)


if __name__ == "__main__":
    main(verbosity=2)
