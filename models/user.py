"""User model: handles authentication and role storage."""

from dataclasses import dataclass
from typing import Optional

import bcrypt

from database.connection import get_connection


@dataclass
class User:
    """Represents a system user (admin or staff)."""

    user_id: Optional[int]
    username: str
    role: str

    @staticmethod
    def create(username: str, password: str, role: str = "staff") -> int:
        """Create a new user with a securely hashed password."""
        password_hash = bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()
        conn = get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute(
                "INSERT INTO users (username, password_hash, role) VALUES (%s, %s, %s)",
                (username, password_hash, role),
            )
            conn.commit()
            return cursor.lastrowid
        finally:
            cursor.close()
            conn.close()

    @staticmethod
    def authenticate(username: str, password: str) -> Optional["User"]:
        """Verify credentials and return a User if valid, else None."""
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute("SELECT * FROM users WHERE username = %s", (username,))
            row = cursor.fetchone()
        finally:
            cursor.close()
            conn.close()

        if row and bcrypt.checkpw(password.encode(), row["password_hash"].encode()):
            return User(user_id=row["user_id"], username=row["username"], role=row["role"])
        return None
