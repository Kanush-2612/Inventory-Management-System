"""MySQL database connection helper."""

import logging
import mysql.connector
from mysql.connector import Error, MySQLConnection

from config.settings import settings

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def get_connection() -> MySQLConnection:
    """Create and return a new MySQL database connection.

    Raises:
        mysql.connector.Error: if the connection cannot be established.
    """
    try:
        connection = mysql.connector.connect(
            host=settings.DB_HOST,
            port=settings.DB_PORT,
            user=settings.DB_USER,
            password=settings.DB_PASSWORD,
            database=settings.DB_NAME,
        )
        return connection
    except Error as e:
        logger.error("Database connection failed: %s", e)
        raise
