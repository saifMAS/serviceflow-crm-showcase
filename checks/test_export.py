"""Check the single synthetic work order used in the local pilot."""
import csv
import unittest
from decimal import Decimal
from pathlib import Path

SAMPLE = Path(__file__).with_name("job.csv")


def jod(fils: str) -> Decimal:
    return Decimal(int(fils)).scaleb(-3)


class ExportTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with SAMPLE.open(encoding="utf-8-sig", newline="") as source:
            cls.rows = list(csv.DictReader(source))

    def test_only_the_expected_job_was_exported(self):
        self.assertEqual([r["jobNumber"] for r in self.rows], ["J-00001"])

    def test_arabic_title_survived_export(self):
        self.assertEqual(self.rows[0]["title"], "صيانة وتنظيف ثلاثة مكيفات")

    def test_completed_job_matches_the_dashboard(self):
        job = self.rows[0]
        self.assertEqual(job["status"], "completed")
        self.assertEqual(job["currencyCode"], "JOD")
        estimate = jod(job["estimatedAmountMinor"])
        final = jod(job["finalAmountMinor"])
        self.assertEqual(estimate, Decimal("150.000"))
        self.assertEqual(final, Decimal("140.000"))
        self.assertEqual(estimate - final, Decimal("10.000"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
