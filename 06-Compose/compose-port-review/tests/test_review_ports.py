import importlib.util
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("compose_ports", ROOT / "scripts" / "review_ports.py")
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class PortTests(unittest.TestCase):
    def test_fixture_collision(self):
        findings = mod.review(json.loads((ROOT / "fixtures" / "config.json").read_text()))
        self.assertTrue(any(reason == "PORT_COLLISION" for _, reason, _ in findings))

    def test_wildcard(self):
        f = mod.review({"services":{"web":{"ports":[{"published":8080}]}}})
        self.assertIn(("web", "WILDCARD_BIND", "8080"), f)

    def test_local_only(self):
        f = mod.review({"services":{"web":{"ports":[{"published":8080,"host_ip":"127.0.0.1"}]}}})
        self.assertEqual(f, [])

    def test_different_ports(self):
        f = mod.review({"services":{"a":{"ports":[{"published":80,"host_ip":"127.0.0.1"}]},"b":{"ports":[{"published":81,"host_ip":"127.0.0.1"}]}}})
        self.assertEqual(f, [])

    def test_invalid(self):
        with self.assertRaises(ValueError):
            mod.review({"services":[]})


if __name__ == "__main__":
    unittest.main()
