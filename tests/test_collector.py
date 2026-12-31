import unittest
from datetime import timezone

from radar.collector import classify, published_date

class CollectorTests(unittest.TestCase):
    def test_classification_detects_airdrop(self):
        self.assertEqual(classify("New airdrop campaign", "", "news"), "airdrop")

    def test_classification_uses_source_fallback(self):
        self.assertEqual(classify("Quarterly ecosystem update", "", "ton"), "project_update")

    def test_iso_date_is_normalized_to_utc(self):
        value = published_date({"published": "2026-12-31T16:02:46+00:00"})
        self.assertEqual(value, "2026-12-31T16:02:46+00:00")

    def test_rfc_date_is_parsed(self):
        value = published_date({"published": "Thu, 31 Dec 2026 16:02:46 GMT"})
        self.assertTrue(value.startswith("2026-12-31T16:02:46"))

if __name__ == "__main__":
    unittest.main()
