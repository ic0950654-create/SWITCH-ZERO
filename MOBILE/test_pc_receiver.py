import json
import threading
import unittest
from http.server import ThreadingHTTPServer
from urllib.error import HTTPError
from urllib.request import Request, urlopen

from MOBILE.pc_receiver import make_handler


class ReceiverTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), make_handler(None))
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
        cls.url = "http://127.0.0.1:%d/status" % cls.server.server_address[1]

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.thread.join(timeout=2)

    def post(self, payload):
        request = Request(self.url, data=json.dumps(payload).encode("utf-8"),
                          headers={"Content-Type": "application/json"}, method="POST")
        return urlopen(request, timeout=2)

    def test_valid_simulation_status_is_acknowledged(self):
        response = self.post({
            "app": "SWITCH-ZERO-Mobile",
            "mode": "simulation_only",
            "controller_connected": True,
            "console_access": False,
        })
        result = json.loads(response.read().decode("utf-8"))
        self.assertEqual(response.status, 200)
        self.assertTrue(result["received"])
        self.assertEqual(result["mode"], "simulation_only")
        self.assertFalse(result["console_access"])

    def test_payload_claiming_console_access_is_rejected(self):
        with self.assertRaises(HTTPError) as error:
            self.post({
                "app": "SWITCH-ZERO-Mobile",
                "mode": "simulation_only",
                "console_access": True,
            })
        self.assertEqual(error.exception.code, 400)

    def test_unknown_endpoint_is_rejected(self):
        request = Request(self.url + "/other", data=b"{}", method="POST")
        with self.assertRaises(HTTPError) as error:
            urlopen(request, timeout=2)
        self.assertEqual(error.exception.code, 404)


if __name__ == "__main__":
    unittest.main()
