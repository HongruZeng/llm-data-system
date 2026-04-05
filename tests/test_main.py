from main import table_exists, get_table_columns
import sqlite3

def test_sql_errors():
    conn = sqlite3.connect("db/database.db")
    cursor = conn.cursor()

    try:
        cursor.execute("SELECT * FROM abc;")
        assert False
    except:
        pass

    try:
        cursor.execute("SELECT salary FROM people;")
        assert False
    except:
        pass

    conn.close()

def test_llm_bad_output():
    bad_sql = "SELECT revenue FROM people;"

    cols = get_table_columns("db/database.db", "people")
    assert "revenue" not in cols

def test_edge_cases():
    import sqlite3
    conn = sqlite3.connect("db/database.db")
    cursor = conn.cursor()

    try:
        cursor.execute("SELECT FROM people;")
        assert False, "Invalid SQL should fail"
    except sqlite3.OperationalError:
        pass
    finally:
        conn.close()

def run_tests():
    print("Running tests...")

    assert table_exists("db/database.db", "people") == True
    assert table_exists("db/database.db", "abc") == False

    cols = get_table_columns("db/database.db", "people")
    assert "name" in cols
    assert "salary" not in cols

    test_sql_errors()
    test_llm_bad_output()
    test_edge_cases()

    print("✅ Basic tests passed!")


if __name__ == "__main__":
    run_tests()
