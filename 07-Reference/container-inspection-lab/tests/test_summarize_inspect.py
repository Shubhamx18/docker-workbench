import importlib.util
from pathlib import Path
import unittest

script = Path(__file__).resolve().parents[1] / "scripts" / "summarize-inspect.py"
spec = importlib.util.spec_from_file_location("docker_summary", script)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


def container(user="", health=None):
    state = {"Status": "running"}
    if health is not None:
        state["Health"] = {"Status": health}
    return {"Name": "/demo", "RestartCount": 3, "State": state,
            "Config": {"User": user, "Env": ["PASSWORD=secret-marker"]},
            "NetworkSettings": {"Networks": {"web": {}}}}


class DockerInspectTests(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(module.summarize([]), [])

    def test_health(self):
        self.assertEqual(module.summarize([container("1001", "healthy")])[0]["health"], "healthy")

    def test_missing_health(self):
        self.assertEqual(module.summarize([container()])[0]["health"], "not configured")

    def test_root_warning(self):
        self.assertTrue(module.summarize([container("root")])[0]["root_user_warning"])
        self.assertFalse(module.summarize([container("1001")])[0]["root_user_warning"])

    def test_sanitized(self):
        self.assertNotIn("secret-marker", repr(module.summarize([container()])))

    def test_wrong_input(self):
        with self.assertRaises(ValueError):
            module.summarize({"not": "a list"})


if __name__ == "__main__":
    unittest.main()
