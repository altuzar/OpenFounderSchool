import hashlib
import json
from pathlib import Path
import shutil
import tempfile
import unittest
from unittest.mock import patch
import zipfile

from test_ofs import ofs


class PackPayloadTests(unittest.TestCase):
    def rewrite_package(self, target, rewrite):
        with zipfile.ZipFile(target) as archive:
            files = {name: archive.read(name) for name in archive.namelist()}
        rewrite(files)
        manifest = json.loads(files.pop('MANIFEST.json'))
        manifest['files'] = {name: hashlib.sha256(data).hexdigest() for name, data in files.items()}
        with zipfile.ZipFile(target, 'w') as archive:
            for name, data in files.items():
                archive.writestr(name, data)
            archive.writestr('MANIFEST.json', json.dumps(manifest))

    def test_detects_stale_generated_files_and_missing_sources(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve() / 'school'
            shutil.copytree(ofs.ROOT, root, ignore=shutil.ignore_patterns('.git', '__pycache__'))
            target = root / 'release/openfounderschool-pi.zip'

            def rewrite(files):
                for name in ('STARTER.md', 'SETUP.md'):
                    files[name] += b'\nOld distribution content.\n'
                del files['tests/test_ofs.py']

            self.rewrite_package(target, rewrite)
            with patch.object(ofs, 'ROOT', root):
                errors = ofs.check()
            self.assertIn('Outdated package: pi/STARTER.md', errors)
            self.assertIn('Outdated package: pi/SETUP.md', errors)
            self.assertIn('Invalid package inventory: pi', errors)
