# Created and owned by Shoukhin.
import unittest,json,copy,tempfile
from pathlib import Path
from unittest.mock import patch,MagicMock
from core import run
E=json.loads(Path(__file__).with_name("example.json").read_text())
class Tests(unittest.TestCase):
    def test_healthy(self):
        self.assertEqual(run(E)["devices"][0]["state"],"healthy")
    def test_bad_status(self):
        self.assertEqual(run(E)["devices"][1]["state"],"unexpected_status")
    def test_unreachable(self):
        d=copy.deepcopy(E);d["observations"][0]["status"]=0;self.assertEqual(run(d)["devices"][0]["state"],"unreachable")
    def test_missing(self):
        self.assertEqual(run(dict(E,observations=[]))["missing"],["device-a","device-b"])
    def test_unsafe(self):
        d=copy.deepcopy(E);d["devices"][0]["origin"]="http://example.test";self.assertRaises(ValueError,run,d)
    def test_live_mock(self):
        from core import live
        with patch("core.http.client.HTTPSConnection") as c:c.return_value.getresponse.return_value.status=200;self.assertTrue(all(x["state"]=="healthy" for x in live(E)["devices"]));self.assertEqual(c.call_count,2)
