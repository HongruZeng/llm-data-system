from modules.llm_adapter import nl_to_sql
import sqlite3
from modules.sql_validator import validate_sql

class QueryService:
    def __init__(self, db_path):
        self.db_path = db_path

    def execute_query(self, query):

        sql_keywords = ["select", "delete", "update", "insert", "drop"]
        if not any(query.lower().startswith(k) for k in sql_keywords):
            sql_query = nl_to_sql(query)

            if sql_query is None:
                return "❌ can't understand your question"

            print(f"🤖 Generate SQL: {sql_query}")
            query = sql_query

        valid, message = validate_sql(query, self.db_path)
        if not valid:
            return f"❌ Invalid query: {message}"

        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        try:
            cursor.execute(query)
            results = cursor.fetchall()
            return results
        except Exception as e:
            return f"❌ Error: {e}"
        finally:
            conn.close()
