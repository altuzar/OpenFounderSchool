from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from test_ofs import ofs


class StudentTemplateTests(unittest.TestCase):
    def test_missing_template_does_not_block_a_retry(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            templates = root / 'templates'
            templates.mkdir()
            for name in ('checkpoint.md', 'family-agreement.md', 'ledger.csv'):
                (templates / name).write_text('template', encoding='utf-8')
            with patch.object(ofs, 'ROOT', root):
                with self.assertRaises(FileNotFoundError):
                    ofs.init_student('learner')
                self.assertFalse((root / 'private/learner').exists())
                (templates / 'weekly-review.md').write_text('review', encoding='utf-8')
                folder = ofs.init_student('learner')
            self.assertEqual((folder / 'weekly-review.md').read_text(encoding='utf-8'), 'review')
