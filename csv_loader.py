from modules.schema_manager import SchemaManager

def load_csv_to_db(csv_path, db_path, table_name):
    df = pd.read_csv(csv_path)

    schema_manager = SchemaManager(db_path)

    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    new_schema = schema_manager.infer_schema_from_df(df)

    if schema_manager.table_exists(table_name):
        existing_schema = schema_manager.get_table_schema(table_name)

        if schema_manager.compare_schema(existing_schema, new_schema):
            print("Schema match → append data")
        else:
            print("Schema mismatch → creating new table")
            create_query = schema_manager.generate_create_table(table_name, new_schema)
            cursor.execute(create_query)
    else:
        create_query = schema_manager.generate_create_table(table_name, new_schema)
        cursor.execute(create_query)

    for _, row in df.iterrows():
        placeholders = ", ".join(["?"] * len(row))
        insert_query = f"INSERT INTO {table_name} ({', '.join(df.columns)}) VALUES ({placeholders})"
        cursor.execute(insert_query, tuple(row))

    conn.commit()
    conn.close()
