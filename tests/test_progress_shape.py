import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from test_ofs import ofs


class ProgressShapeTests(unittest.TestCase):
    def test_complete_rejects_invalid_state_without_overwriting_it(self):
        malformed = [
            [],
            {'alias': 'learner', 'completed': 'y1-w01'},
            {'alias': 'learner', 'completed': [2]},
        ]
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            folder = root / 'private/learner'
            folder.mkdir(parents=True)
            state_path = folder / 'progress.json'
            plan = ofs.load_plan()
            with patch.object(ofs, 'ROOT', root), patch.object(ofs, 'load_plan', return_value=plan):
                for state in malformed:
                    with self.subTest(state=state):
                        before = json.dumps(state)
                        state_path.write_text(before, encoding='utf-8')
                        with self.assertRaisesRegex(ValueError, 'Progress file must contain'):
                            ofs.mark_progress('learner', 1, 1)
                        self.assertEqual(state_path.read_text(encoding='utf-8'), before)
