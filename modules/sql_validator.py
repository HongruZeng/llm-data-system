import sqlite3

def validate_sql(query, db_path):
    query_lower = query.lower()

    if not query_lower.startswith("select"):
        return False, "Only SELECT queries are allowed"

    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
    tables = [t[0] for t in cursor.fetchall()]

    if "from" in query_lower:
        table = query_lower.split("from")[1].strip().split()[0]
        if table not in tables:
            return False, f"Table '{table}' does not exist"

    conn.close()
    return True, "OK"
