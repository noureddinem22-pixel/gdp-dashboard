import csv
import py_compile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class GdpDashboardTest(unittest.TestCase):
    def test_gdp_csv_has_expected_columns(self):
        with (ROOT / "data" / "gdp_data.csv").open(
            newline="", encoding="utf-8"
        ) as handle:
            header = next(csv.reader(handle))
        self.assertIn("Country Code", header)
        self.assertIn("1960", header)
        self.assertIn("2022", header)

    def test_streamlit_app_compiles(self):
        py_compile.compile(str(ROOT / "streamlit_app.py"), doraise=True)


if __name__ == "__main__":
    unittest.main()
