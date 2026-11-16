"""Checks for the frozen model and the CSV product path."""

import unittest

from app.csv_io import analyze_rows, export_csv, parse_csv
from src.product_model import load_frozen_dataset, load_model


class ProductFlowTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.model = load_model()

    def test_model_uses_frozen_train_split(self):
        dataset = load_frozen_dataset()
        self.assertEqual(self.model.train_count, 315)
        self.assertEqual(dataset.split_counts, {"Train": 315, "Validation": 63, "Test": 72})
        self.assertEqual(self.model.dataset_sha256, dataset.sha256)

    def test_single_predictions(self):
        results = self.model.predict([
            "الخدمة ممتازة والطلب وصل في معاده",
            "الطلب اتأخر ومحدش رد عليا",
        ])
        self.assertEqual([result.label for result in results], ["Positive", "Negative"])
        self.assertTrue(all(0 <= result.probability <= 1 for result in results))

    def test_csv_keeps_row_errors(self):
        rows, columns = parse_csv("message,id\nالخدمة ممتازة,1\n,2\n".encode("utf-8-sig"))
        self.assertEqual(columns, ["message", "id"])
        results = analyze_rows(rows, "message", self.model)
        self.assertEqual(results[0]["sentiment"], "Positive")
        self.assertEqual(results[1]["sentiment"], "")
        self.assertTrue(results[1]["error"])

    def test_csv_rejects_conflicting_headers_and_escapes_formulas(self):
        with self.assertRaises(ValueError):
            parse_csv(b"message,error\nhello,x\n")
        exported = export_csv([{"message": "=2+2", "sentiment": "Neutral"}])
        self.assertTrue(exported.decode("utf-8-sig").splitlines()[1].startswith("'=2+2"))


if __name__ == "__main__":
    unittest.main()
