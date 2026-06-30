"""Sales service: creates sales and automatically deducts stock."""

import logging
from typing import Optional

from database.connection import get_connection
from models.product import Product

logger = logging.getLogger(__name__)


class InsufficientStockError(Exception):
    """Raised when a sale would reduce stock below zero."""


def record_sale(product_id: int, quantity_sold: int) -> int:
    """Record a sale, deduct stock, and return the new sale_id.

    Args:
        product_id: ID of the product being sold.
        quantity_sold: Number of units sold (must be positive).

    Raises:
        ValueError: if quantity_sold is not positive or product doesn't exist.
        InsufficientStockError: if there isn't enough stock to fulfil the sale.
    """
    if quantity_sold <= 0:
        raise ValueError("quantity_sold must be greater than zero")

    product = Product.get_by_id(product_id)
    if product is None:
        raise ValueError(f"Product {product_id} does not exist")

    if product["quantity"] < quantity_sold:
        raise InsufficientStockError(
            f"Only {product['quantity']} units of '{product['name']}' available"
        )

    total_price = float(product["price"]) * quantity_sold

    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute(
            "INSERT INTO sales (product_id, quantity_sold, total_price) VALUES (%s, %s, %s)",
            (product_id, quantity_sold, total_price),
        )
        sale_id = cursor.lastrowid

        cursor.execute(
            "UPDATE products SET quantity = quantity - %s WHERE product_id = %s",
            (quantity_sold, product_id),
        )
        conn.commit()
        logger.info("Sale #%s recorded for product %s (qty=%s)", sale_id, product_id, quantity_sold)
        return sale_id
    except Exception:
        conn.rollback()
        raise
    finally:
        cursor.close()
        conn.close()


def sales_summary(period: str = "daily") -> list[dict]:
    """Return aggregated sales totals grouped by day, month, or year.

    Args:
        period: one of 'daily', 'monthly', 'yearly'.
    """
    date_format = {
        "daily": "%Y-%m-%d",
        "monthly": "%Y-%m",
        "yearly": "%Y",
    }.get(period)

    if date_format is None:
        raise ValueError("period must be 'daily', 'monthly', or 'yearly'")

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    try:
        cursor.execute(
            f"""SELECT DATE_FORMAT(sale_date, '{date_format}') AS period,
                       SUM(total_price) AS revenue,
                       SUM(quantity_sold) AS units_sold
                FROM sales
                GROUP BY period
                ORDER BY period DESC"""
        )
        return cursor.fetchall()
    finally:
        cursor.close()
        conn.close()
