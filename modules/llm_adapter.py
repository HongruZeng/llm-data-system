def nl_to_sql(user_input):
    user_input = user_input.lower()

    if "all" in user_input or "全部" in user_input:
        return "SELECT * FROM people"

    if "age" in user_input and "max" in user_input:
        return "SELECT * FROM people ORDER BY age DESC LIMIT 1"

    if "age" in user_input and "min" in user_input:
        return "SELECT * FROM people ORDER BY age ASC LIMIT 1"

    return None
