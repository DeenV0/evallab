import json
import unittest
from generate import ROOT, build


class BankTests(unittest.TestCase):
    def test_published_copy(self):
        source=(ROOT/'lab/bank.js').read_text(encoding='utf8')
        self.assertEqual(json.loads(source.removeprefix('const bank = ').strip().removesuffix(';')),build())

    def test_unique(self):
        rows=build()
        self.assertEqual(len(rows),100)
        self.assertEqual(len({r['prompt'] for r in rows}),100)
        self.assertEqual(len({r['id'] for r in rows}),100)

    def test_labels(self):
        self.assertEqual({r['key'] for r in build()},{'A','B','tie','neither'})
        for row in build():
            self.assertNotEqual(row['A'],row['B'])
            self.assertTrue(row['vi'] and row['en'])

    def test_generated_answers(self):
        for r in build()[12:]:
            self.assertTrue(r['en'].endswith('→ '+r[r['key']]+'.'))
