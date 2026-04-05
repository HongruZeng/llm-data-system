from modules.csv_loader import load_csv_to_db
import sqlite3

def table_exists(db_path, table_name):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    cursor.execute(
        "SELECT name FROM sqlite_master WHERE type='table' AND name=?;",
        (table_name,)
    )

    result = cursor.fetchone()
    conn.close()

    return result is not None

def get_table_columns(db_path, table_name):
    import sqlite3
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    cursor.execute(f"PRAGMA table_info({table_name})")
    columns = [row[1] for row in cursor.fetchall()]

    conn.close()
    return columns

def main():
    print("Welcome to your DB system!")
    print("Type 'help' to see commands.")

    while True:
        cmd = input(">>> ").strip()

        if cmd == "exit":
            print("Bye!")
            break

        elif cmd == "help":
            print("Commands:")
            print("  load <csv_path> <table_name>")
            print("  exit")

        elif cmd.startswith("load"):

            parts = cmd.split()

            if len(parts) != 3:
                print("Usage: load <csv_path> <table_name>")
                continue

            csv_path = parts[1]
            table_name = parts[2]

            try:
                load_csv_to_db(csv_path, "db/database.db", table_name)
                print("✅ Loaded successfully!")
            except Exception as e:
                print("❌ Error:", e)

        elif any(cmd.lower().startswith(k) for k in ["select", "delete", "insert", "update"]):

            if not cmd.lower().startswith("select"):
                print("❌ Only SELECT queries are allowed")
                continue

            try:
                conn = sqlite3.connect("db/database.db")
                cursor = conn.cursor()

                cmd_lower = cmd.lower()

                table_name = None

                if "from" in cmd_lower:
                    try:
                        table_name = cmd_lower.split("from")[1].strip().split()[0].replace(";", "")
                    except:
                        table_name = None

                if table_name is None:
                    print("❌ Could not parse table name")
                    conn.close()
                    continue

                if not table_exists("db/database.db", table_name):
                    print(f"❌ Table '{table_name}' does not exist")
                    conn.close()
                    continue

                columns_in_table = get_table_columns("db/database.db", table_name)
                    
                select_part = cmd.lower().split("from")[0].replace("select", "").strip()
                
                if select_part != "*":
                    pass

                elif select_part != "*":
                    requested_columns = [col.strip() for col in select_part.split(",")]
                    
                    error_flag = False
        
                    for col in requested_columns:
                        if col not in columns_in_table:
                            print(f"❌ Column '{col}' does not exist")
                            error_flag = True
            
                    if error_flag:
                        conn.close()
                        continue
               
                cursor.execute(cmd)
                rows = cursor.fetchall()
   
                for row in rows:
                    print(row)

                conn.close()

            except Exception as e:
                print(f"❌ SQL Error: {e}")

        else:
            print("Unknown command. Type 'help'")

if __name__ == "__main__":
    main()
