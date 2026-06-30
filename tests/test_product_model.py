"""Unit tests for Product model helper logic that doesn't need a live DB."""

import unittest

from models.product import Product


class TestProductDataclass(unittest.TestCase):
    def test_product_creation_holds_expected_fields(self):
        p = Product(
            product_id=1, sku="SKU-1", name="Test Item",
            category_id=None, supplier_id=None, price=99.99,
            quantity=10, reorder_level=5,
        )
        self.assertEqual(p.sku, "SKU-1")
        self.assertEqual(p.quantity, 10)
        self.assertEqual(p.reorder_level, 5)

    def test_default_reorder_level(self):
        p = Product(
            product_id=None, sku="SKU-2", name="Another Item",
            category_id=1, supplier_id=1, price=20.0, quantity=3,
        )
        self.assertEqual(p.reorder_level, 5)


if __name__ == "__main__":
    unittest.main()
