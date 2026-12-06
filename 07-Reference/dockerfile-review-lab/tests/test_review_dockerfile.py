import importlib.util
from pathlib import Path
import unittest
p=Path(__file__).resolve().parents[1]
s=importlib.util.spec_from_file_location('docker_audit',p/'scripts/review_dockerfile.py')
m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
class DockerTests(unittest.TestCase):
    def test_good(self):
        self.assertEqual(m.review('FROM alpine:3.20\nUSER 1000\nCOPY . /app'),[])
    def test_latest(self):
        self.assertIn((1,'D001'),m.review('FROM alpine:latest\nUSER 1000'))
    def test_untagged(self):
        self.assertIn((1,'D001'),m.review('FROM ubuntu\nUSER 1000'))
    def test_add(self):
        self.assertIn((2,'D003'),m.review('FROM alpine:3.20\nADD foo /app\nUSER 1000'))
    def test_root_default(self):
        self.assertIn((0,'D002'),m.review('FROM alpine:3.20'))
    def test_fixture(self):
        self.assertEqual(len(m.review((p/'fixtures/Dockerfile').read_text())),3)
if __name__=='__main__':unittest.main()
