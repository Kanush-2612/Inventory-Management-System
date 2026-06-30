"""Product model: represents inventory items and their database operations."""

import logging
from dataclasses import dataclass
from typing import Optional

from database.connection import get_connection

logger = logging.getLogger(__name__)


@dataclass
class Product:
    """Represents a single product in inventory."""

    product_id: Optional[int]
    sku: str
    name: str
    category_id: Optional[int]
    supplier_id: Optional[int]
    price: float
    quantity: int
    reorder_level: int = 5

    @staticmethod
    def create(sku: str, name: str, price: float, quantity: int,
               category_id: Optional[int] = None, supplier_id: Optional[int] = None,
               reorder_level: int = 5) -> int:
        """Insert a new product and return its generated product_id."""
        conn = get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute(
                """INSERT INTO products
                   (sku, name, category_id, supplier_id, price, quantity, reorder_level)
                   VALUES (%s, %s, %s, %s, %s, %s, %s)""",
                (sku, name, category_id, supplier_id, price, quantity, reorder_level),
            )
            conn.commit()
            return cursor.lastrowid
        finally:
            cursor.close()
            conn.close()

    @staticmethod
    def get_by_id(product_id: int) -> Optional[dict]:
        """Fetch a single product by its ID."""
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute("SELECT * FROM products WHERE product_id = %s", (product_id,))
            return cursor.fetchone()
        finally:
            cursor.close()
            conn.close()

    @staticmethod
    def get_all() -> list[dict]:
        """Return all products."""
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute("SELECT * FROM products ORDER BY name")
            return cursor.fetchall()
        finally:
            cursor.close()
            conn.close()

    @staticmethod
    def search(keyword: str) -> list[dict]:
        """Search products by name using SQL LIKE."""
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute(
                "SELECT * FROM products WHERE name LIKE %s ORDER BY name",
                (f"%{keyword}%",),
            )
            return cursor.fetchall()
        finally:
            cursor.close()
            conn.close()

    @staticmethod
    def update(product_id: int, **fields) -> bool:
        """Update arbitrary product fields. Returns True if a row was changed."""
        if not fields:
            return False
        allowed = {"name", "price", "quantity", "reorder_level", "category_id", "supplier_id"}
        updates = {k: v for k, v in fields.items() if k in allowed}
        if not updates:
            return False

        set_clause = ", ".join(f"{col} = %s" for col in updates)
        values = list(updates.values()) + [product_id]

        conn = get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute(f"UPDATE products SET {set_clause} WHERE product_id = %s", values)
            conn.commit()
            return cursor.rowcount > 0
        finally:
            cursor.close()
            conn.close()

    @staticmethod
    def delete(product_id: int) -> bool:
        """Delete a product by ID. Returns True if a row was removed."""
        conn = get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute("DELETE FROM products WHERE product_id = %s", (product_id,))
            conn.commit()
            return cursor.rowcount > 0
        finally:
            cursor.close()
            conn.close()

    @staticmethod
    def low_stock() -> list[dict]:
        """Return products at or below their reorder level."""
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute("SELECT * FROM products WHERE quantity <= reorder_level")
            return cursor.fetchall()
        finally:
            cursor.close()
            conn.close()
