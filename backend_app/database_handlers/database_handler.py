import sqlite3
import os
from utils.logger import logger


project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class DatabaseHandler:
    def __init__(self, db_path: str = os.path.join(project_root, "database_handlers", "my_database.db")):
        self.db_path = db_path

    def connect(self) -> sqlite3.Connection:
        """
        Connect to the database
        :return: Database connection
        """
        logger.info("Connecting to database")
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn

    def execute_query(self, query: str) -> list[dict]:
        """
        Execute a query
        :param query: query to execute
        :return: the result of the query
        """
        logger.info("Executing query")
        conn = self.connect()
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        cursor.execute(query)
        rows = cursor.fetchall()
        rows = [dict(row) for row in rows]
        conn.close()
        return rows

