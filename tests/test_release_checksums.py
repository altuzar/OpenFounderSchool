from pathlib import Path
import shutil
import tempfile
import unittest
from unittest.mock import patch

from test_ofs import ofs


class ReleaseChecksumTests(unittest.TestCase):
    def test_check_rejects_a_stale_download_checksum(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve() / 'school'
            shutil.copytree(ofs.ROOT, root, ignore=shutil.ignore_patterns('.git', '__pycache__'))
            index = root / 'release/SHA256SUMS'
            actual = index.read_text(encoding='utf-8')
            _, rest = actual.split('  ', 1)
            index.write_text('0' * 64 + '  ' + rest, encoding='utf-8')
            with patch.object(ofs, 'ROOT', root):
                self.assertIn('Outdated archive checksums: release/SHA256SUMS', ofs.check())
