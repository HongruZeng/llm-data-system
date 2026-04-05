from modules.query_service import QueryService

def test_select_query():
    service = QueryService("db/database.db")
    result = service.execute_query("SELECT * FROM people")
    
    assert isinstance(result, list)
    assert len(result) > 0


def test_invalid_query():
    service = QueryService("db/database.db")
    result = service.execute_query("DELETE FROM people")
    
    assert "Invalid query" in result
