from modules.schema_manager import SchemaManager
import pandas as pd
import sqlite3

def load_csv_to_db(csv_path, db_path, table_name):

    df = pd.read_csv(csv_path)

    sm = SchemaManager(db_path)

    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    new_schema = sm.infer_schema_from_df(df)

    if sm.table_exists(table_name):

        existing_schema = sm.get_table_schema(table_name)

        print("EXISTING:", existing_schema)
        print("NEW:", new_schema)
 
        if sm.compare_schema(existing_schema, new_schema):
            print("Schema match → append data")

            for row in df.values:
                placeholders = ", ".join(["?"] * len(row))
                insert_query = f"INSERT INTO {table_name} ({', '.join(df.columns)}) VALUES ({placeholders})"
                cursor.execute(insert_query, tuple(row))
        else:
            print("Schema mismatch → creating new table")
            sm.log_error(f"Schema mismatch for table {table_name}")

            cursor.execute(f"DROP TABLE IF EXISTS {table_name}")

            create_query = sm.generate_create_table(table_name, new_schema)
            cursor.execute(create_query)
  
            for row in df.values:
                placeholders = ", ".join(["?"] * len(row))
                insert_query = f"INSERT INTO {table_name} ({', '.join(df.columns)}) VALUES ({placeholders})"
                cursor.execute(insert_query, tuple(row))

    else:
        print("Table does not exist → creating new table")

        create_query = sm.generate_create_table(table_name, new_schema)
        cursor.execute(create_query)

        for _, row in df.iterrows():
            placeholders = ", ".join(["?"] * len(row))
            insert_query = f"INSERT INTO {table_name} ({', '.join(df.columns)}) VALUES ({placeholders})"
            cursor.execute(insert_query, tuple(row))

    conn.commit()
    conn.close()

def generate_create_table(self, table_name, schema):
    columns = []

    for col, col_type in schema.items():
        columns.append(f"{col} {col_type}")

    columns.insert(0, "id INTEGER PRIMARY KEY AUTOINCREMENT")

    columns_sql = ", ".join(columns)

    return f"CREATE TABLE {table_name} ({columns_sql});"
