from pathlib import Path
import shutil
import tempfile
import unittest
from unittest.mock import patch
import zipfile

from test_ofs import ofs


class ArchiveHostTests(unittest.TestCase):
    def test_recorded_file_attributes_are_host_independent(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve() / 'school'
            shutil.copytree(ofs.ROOT, root, ignore=shutil.ignore_patterns('.git', '__pycache__'))
            with patch.object(ofs, 'ROOT', root), patch.object(ofs, 'PLATFORMS', ('pi',)):
                [target] = ofs.pack()
                expected = target.read_bytes()
                with patch.object(zipfile.sys, 'platform', 'win32'):
                    ofs.pack()
                self.assertEqual(target.read_bytes(), expected)
                with zipfile.ZipFile(target) as archive:
                    self.assertEqual(archive.getinfo('STARTER.md').create_system, 3)
