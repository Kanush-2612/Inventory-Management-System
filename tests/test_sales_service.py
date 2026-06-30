"""Unit tests for the sales service business logic.

These tests focus on validation logic that doesn't require a live DB
connection (record_sale's guard clauses). For full integration tests
against a real MySQL instance, see tests/test_integration.py.
"""

import unittest
from unittest.mock import patch

from services.sales_service import record_sale, InsufficientStockError


class TestRecordSaleValidation(unittest.TestCase):
    def test_zero_quantity_raises_value_error(self):
        with self.assertRaises(ValueError):
            record_sale(product_id=1, quantity_sold=0)

    def test_negative_quantity_raises_value_error(self):
        with self.assertRaises(ValueError):
            record_sale(product_id=1, quantity_sold=-5)

    @patch("services.sales_service.Product.get_by_id", return_value=None)
    def test_nonexistent_product_raises_value_error(self, mock_get):
        with self.assertRaises(ValueError):
            record_sale(product_id=999, quantity_sold=1)

    @patch("services.sales_service.Product.get_by_id")
    def test_insufficient_stock_raises_custom_error(self, mock_get):
        mock_get.return_value = {"product_id": 1, "name": "Widget", "price": 10.0, "quantity": 2}
        with self.assertRaises(InsufficientStockError):
            record_sale(product_id=1, quantity_sold=5)


class TestSalesSummaryValidation(unittest.TestCase):
    def test_invalid_period_raises_value_error(self):
        from services.sales_service import sales_summary
        with self.assertRaises(ValueError):
            sales_summary(period="weekly")


if __name__ == "__main__":
    unittest.main()
