import json, subprocess, sys, tempfile, unittest
from pathlib import Path
from main import analyze, parse_json

class ProjectTests(unittest.TestCase):
    def test_result_01(self):
        self.assertEqual(analyze({'lines': [{'qty': 2, 'unit_cents': 100, 'tax_bps': 500}], 'declared_cents': 210}), {'net': 200, 'tax': 10, 'total': 210, 'difference': 0})

    def test_result_02(self):
        self.assertEqual(analyze({'lines': [], 'declared_cents': 1}), {'net': 0, 'tax': 0, 'total': 0, 'difference': 1})

    def test_result_03(self):
        self.assertEqual(analyze({'lines': [{'qty': 1, 'unit_cents': 1, 'tax_bps': 5000}], 'declared_cents': 2}), {'net': 1, 'tax': 1, 'total': 2, 'difference': 0})

    def test_result_04(self):
        self.assertEqual(analyze({'lines': [{'qty': 1, 'unit_cents': 1, 'tax_bps': 4999}], 'declared_cents': 1}), {'net': 1, 'tax': 0, 'total': 1, 'difference': 0})

    def test_result_05(self):
        self.assertEqual(analyze({'lines': [{'qty': 0, 'unit_cents': 10, 'tax_bps': 1000}], 'declared_cents': 0}), {'net': 0, 'tax': 0, 'total': 0, 'difference': 0})

    def test_result_06(self):
        self.assertEqual(analyze({'lines': [{'qty': 1, 'unit_cents': 100, 'tax_bps': 0}], 'declared_cents': 90}), {'net': 100, 'tax': 0, 'total': 100, 'difference': -10})

    def test_invalid_01(self):
        with self.assertRaises(ValueError): analyze({'lines': [], 'declared_cents': -1})

    def test_invalid_02(self):
        with self.assertRaises(ValueError): analyze({'lines': [{'qty': 1, 'unit_cents': 1, 'tax_bps': 10001}], 'declared_cents': 0})

    def test_invalid_03(self):
        with self.assertRaises(ValueError): analyze({'lines': [{'qty': True, 'unit_cents': 1, 'tax_bps': 0}], 'declared_cents': 0})

    def test_invalid_04(self):
        with self.assertRaises(ValueError): analyze({'lines': None, 'declared_cents': 0})

    def test_cli_demo(self):
        run=subprocess.run([sys.executable,'main.py','examples/input.json'],capture_output=True,text=True,check=True)
        self.assertEqual(json.loads(run.stdout),json.loads(Path('examples/output.json').read_text()))

    def test_cli_invalid_json(self):
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp)/'bad.json'; path.write_text('{')
            run=subprocess.run([sys.executable,'main.py',str(path)],capture_output=True,text=True)
            self.assertEqual(run.returncode,2)

    def test_duplicate_json_key(self):
        with self.assertRaises(ValueError): parse_json('{"a":1,"a":2}')
