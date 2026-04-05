import datetime
import sqlite3

class SchemaManager:
    def __init__(self, db_path):
        self.db_path = db_path

    def get_table_schema(self, table_name):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        cursor.execute(f"PRAGMA table_info({table_name})")
        rows = cursor.fetchall()

        conn.close()

        if not rows:
            return None

        schema = {}
        for row in rows:
            col_name = row[1]
            col_type = row[2]
            schema[col_name] = col_type
 
        return schema

    def generate_create_table(self, table_name, schema):
        columns = ["id INTEGER PRIMARY KEY AUTOINCREMENT"]

        for col, dtype in schema.items():
            columns.append(f"{col} {dtype}")

        col_str = ", ".join(columns)

        return f"CREATE TABLE IF NOT EXISTS {table_name} ({col_str});"

    def infer_schema_from_df(self, df):
        type_map = {
            "object": "TEXT",
            "int64": "INTEGER",
            "float64": "REAL"
        }

        schema = {}
        for col in df.columns:
            dtype = str(df[col].dtype)
            schema[col] = type_map.get(dtype, "TEXT")
    
        return schema
    def compare_schema(self, existing, new):
        existing_filtered = {
            k: v for k, v in existing.items() if k != "id"
        }
        return existing_filtered == new

    def log_error(self, message):
        with open("error_log.txt", "a") as f:
            f.write(f"{datetime.datetime.now()} - {message}\n")

    def table_exists(self, table_name):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        cursor.execute(
            "SELECT name FROM sqlite_master WHERE type='table' AND name=?;",
            (table_name,)
        )

        result = cursor.fetchone()

        conn.close()

        return result is not None
