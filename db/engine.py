import psycopg2
from psycopg2.extras import RealDictCursor
import streamlit as st
from typing import Optional


class DatabaseEngine:
    def __init__(self):
        self.connection = None
        self._connect()

    def _connect(self):
        try:
            secrets = st.secrets.get("postgres", {})
            self.connection = psycopg2.connect(
                host=secrets.get("DB_HOST", "localhost"),
                port=secrets.get("DB_PORT", 5432),
                database=secrets.get("DB_NAME", "db"),
                user=secrets.get("DB_USER", "postgres"),
                password=secrets.get("DB_PASSWORD", "")
            )
        except Exception as e:
            st.error(f"Database connection failed: {e}")
            self.connection = None

    def execute(self, query: str, params: tuple = None):
        if not self.connection:
            return None

        try:
            with self.connection.cursor(cursor_factory=RealDictCursor) as cursor:
                cursor.execute(query, params)
                if cursor.description:
                    return [dict(row) for row in cursor.fetchall()]
                self.connection.commit()
                return []
        except Exception as e:
            self.connection.rollback()
            raise e

    def close(self):
        if self.connection:
            self.connection.close()


def get_db():
    if "db_engine" not in st.session_state:
        st.session_state["db_engine"] = DatabaseEngine()
    return st.session_state["db_engine"]
