from pathlib import Path
import tempfile
import unittest

from test_ofs import ofs


class LedgerCSVTests(unittest.TestCase):
    def test_rejects_unterminated_evidence_quote(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'ledger.csv'
            path.write_text(','.join(ofs.FIELDS) + '\n'
                            'id,2026-01-01,revenue,10,USD,1,real,"unterminated\n',
                            encoding='utf-8')
            with self.assertRaisesRegex(ValueError, 'Invalid CSV near line 2'):
                ofs.cash_indicator(path)

    def test_allows_quoted_multiline_evidence(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'ledger.csv'
            path.write_text(','.join(ofs.FIELDS) + '\n'
                            'id,2026-01-01,revenue,10,USD,1,real,"line one,\nline two"\n',
                            encoding='utf-8')
            self.assertEqual(ofs.cash_indicator(path)['cash_basis_indicator_usd'], '10.00')
