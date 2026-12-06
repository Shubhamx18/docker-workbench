import importlib.util
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('image_review', ROOT/'scripts'/'check_images.py')
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class ImageTests(unittest.TestCase):
    def test_untagged(self):
        self.assertEqual(mod.check('nginx'), 'IMPLICIT_TAG')

    def test_latest(self):
        self.assertEqual(mod.check('alpine:latest'), 'LATEST_TAG')

    def test_versioned(self):
        self.assertEqual(mod.check('localhost:5000/app:1.0'), 'EXPLICIT_TAG')

    def test_digest(self):
        self.assertEqual(mod.check('nginx@sha256:'+'a'*64), 'DIGEST_PINNED')

    def test_bad_digest(self):
        self.assertEqual(mod.check('nginx@sha256:abc'), 'INVALID_DIGEST')

    def test_fixture(self):
        self.assertEqual(len(mod.read_images((ROOT/'fixtures'/'images.txt').read_text())), 5)


if __name__ == '__main__':
    unittest.main()
