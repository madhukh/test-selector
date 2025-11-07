"""
PostgreSQL Database Manager for TestSelector.com
Provides connection pooling and query execution methods
"""

import psycopg2
from psycopg2 import pool, extras
from typing import Optional, List, Dict, Any, Tuple
import os
import logging
from contextlib import contextmanager

logger = logging.getLogger(__name__)


class DatabaseManager:
    """
    PostgreSQL database manager with connection pooling
    Compatible with existing FastAPI code expecting execute_insert/execute_query methods
    """

    def __init__(self,
                 dbname: str = None,
                 user: str = None,
                 password: str = None,
                 host: str = None,
                 port: int = None,
                 min_conn: int = 2,
                 max_conn: int = 10):
        """
        Initialize database connection pool

        Args:
            dbname: Database name (default: from env or 'testselector_db')
            user: Database user (default: from env or current user)
            password: Database password (default: from env or empty)
            host: Database host (default: 'localhost')
            port: Database port (default: 5432)
            min_conn: Minimum connections in pool
            max_conn: Maximum connections in pool
        """
        self.dbname = dbname or os.getenv('POSTGRES_DB', 'testselector_db')
        self.user = user or os.getenv('POSTGRES_USER', os.getenv('USER', 'postgres'))
        self.password = password or os.getenv('POSTGRES_PASSWORD', '')
        self.host = host or os.getenv('POSTGRES_HOST', 'localhost')
        self.port = port or int(os.getenv('POSTGRES_PORT', 5432))

        # Create connection pool
        try:
            self.connection_pool = psycopg2.pool.SimpleConnectionPool(
                min_conn,
                max_conn,
                dbname=self.dbname,
                user=self.user,
                password=self.password,
                host=self.host,
                port=self.port
            )
            logger.info(f"Database pool created: {self.dbname}@{self.host}:{self.port}")
        except Exception as e:
            logger.error(f"Failed to create database pool: {e}")
            raise

    @contextmanager
    def get_connection(self):
        """
        Context manager for getting a connection from the pool
        Automatically returns connection to pool when done
        """
        conn = None
        try:
            conn = self.connection_pool.getconn()
            yield conn
        finally:
            if conn:
                self.connection_pool.putconn(conn)

    def execute_query(self, query: str, params: Tuple = None) -> List[Tuple]:
        """
        Execute a SELECT query and return all results
        Compatible with SQLite-style interface

        Args:
            query: SQL query string
            params: Query parameters tuple

        Returns:
            List of tuples with query results
        """
        with self.get_connection() as conn:
            with conn.cursor() as cur:
                try:
                    if params:
                        cur.execute(query, params)
                    else:
                        cur.execute(query)
                    results = cur.fetchall()
                    return results
                except Exception as e:
                    logger.error(f"Query execution failed: {e}")
                    logger.error(f"Query: {query}")
                    logger.error(f"Params: {params}")
                    conn.rollback()
                    raise

    def execute_query_dict(self, query: str, params: Tuple = None) -> List[Dict[str, Any]]:
        """
        Execute a SELECT query and return results as list of dictionaries

        Args:
            query: SQL query string
            params: Query parameters tuple

        Returns:
            List of dictionaries with query results
        """
        with self.get_connection() as conn:
            with conn.cursor(cursor_factory=extras.RealDictCursor) as cur:
                try:
                    if params:
                        cur.execute(query, params)
                    else:
                        cur.execute(query)
                    results = cur.fetchall()
                    return [dict(row) for row in results]
                except Exception as e:
                    logger.error(f"Query execution failed: {e}")
                    conn.rollback()
                    raise

    def execute_insert(self, query: str, params: Tuple = None) -> Optional[int]:
        """
        Execute an INSERT query and return the inserted row ID
        Compatible with SQLite-style interface

        Args:
            query: SQL INSERT query string
            params: Query parameters tuple

        Returns:
            ID of inserted row (from RETURNING id) or None
        """
        with self.get_connection() as conn:
            with conn.cursor() as cur:
                try:
                    # Modify query to add RETURNING id if not present
                    query_upper = query.upper().strip()
                    if 'RETURNING' not in query_upper:
                        query = query.rstrip().rstrip(';') + ' RETURNING id;'

                    if params:
                        cur.execute(query, params)
                    else:
                        cur.execute(query)

                    # Get the returned ID
                    result = cur.fetchone()
                    conn.commit()

                    if result:
                        return result[0]
                    return None

                except Exception as e:
                    logger.error(f"Insert execution failed: {e}")
                    logger.error(f"Query: {query}")
                    logger.error(f"Params: {params}")
                    conn.rollback()
                    raise

    def execute_update(self, query: str, params: Tuple = None) -> int:
        """
        Execute an UPDATE query and return number of rows affected

        Args:
            query: SQL UPDATE query string
            params: Query parameters tuple

        Returns:
            Number of rows affected
        """
        with self.get_connection() as conn:
            with conn.cursor() as cur:
                try:
                    if params:
                        cur.execute(query, params)
                    else:
                        cur.execute(query)

                    rows_affected = cur.rowcount
                    conn.commit()
                    return rows_affected

                except Exception as e:
                    logger.error(f"Update execution failed: {e}")
                    conn.rollback()
                    raise

    def execute_delete(self, query: str, params: Tuple = None) -> int:
        """
        Execute a DELETE query and return number of rows deleted

        Args:
            query: SQL DELETE query string
            params: Query parameters tuple

        Returns:
            Number of rows deleted
        """
        with self.get_connection() as conn:
            with conn.cursor() as cur:
                try:
                    if params:
                        cur.execute(query, params)
                    else:
                        cur.execute(query)

                    rows_deleted = cur.rowcount
                    conn.commit()
                    return rows_deleted

                except Exception as e:
                    logger.error(f"Delete execution failed: {e}")
                    conn.rollback()
                    raise

    def close(self):
        """Close all connections in the pool"""
        if self.connection_pool:
            self.connection_pool.closeall()
            logger.info("Database connection pool closed")


# Global database manager instance
_db_manager = None


def get_db_manager() -> DatabaseManager:
    """
    Get or create the global database manager instance
    Singleton pattern for connection pool reuse
    """
    global _db_manager
    if _db_manager is None:
        _db_manager = DatabaseManager()
    return _db_manager


def close_db_manager():
    """Close the global database manager"""
    global _db_manager
    if _db_manager:
        _db_manager.close()
        _db_manager = None
