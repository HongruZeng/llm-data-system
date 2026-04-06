# LLM Data System

## Overview

This project implements a lightweight database system with SQL validation and safe integration for LLM-generated queries.

The system allows users to:

* Load CSV files into a SQLite database
* Execute SQL SELECT queries
* Validate queries before execution
* Prevent invalid or hallucinated SQL from running

---

## Features

* CSV → SQLite database loader
* SELECT-only query enforcement
* Table existence validation
* Column existence validation
* Error handling with clear messages
* Modular system design
* Basic test suite for correctness and robustness

---

## System Architecture

The system is organized into modular components:

* `main.py`
  CLI interface for user interaction

* `modules/csv_loader.py`
  Loads CSV files into SQLite database

* `modules/schema_manager.py`
  Handles table and column validation

* `modules/query_service.py`
  Executes validated SQL queries

* `modules/sql_validator.py`
  Ensures SQL safety (SELECT-only, syntax checks)

* `modules/llm_adapter.py`
  Simulates LLM-generated SQL input

* `tests/`
  Contains test cases for validation and robustness

---

## LLM Safety Design

This system is designed following secure AI principles:

* LLM output is treated as **untrusted input**
* SQL is **validated before execution**
* Only `SELECT` queries are allowed
* Invalid tables or columns are rejected
* The LLM adapter **never executes SQL directly**

---

## How to Run

Run the system:

```bash
python3 main.py
```

---

## Example Queries

Valid queries:

```sql
SELECT * FROM people;
SELECT name FROM people;
```

Invalid queries:

```sql
SELECT salary FROM people;   -- column does not exist
DELETE FROM people;          -- not allowed
SELECT FROM people;          -- syntax error
```

---

## Running Tests

Run tests using:

```bash
python3 -m tests.test_main
```

---

## Design Decisions

* Separation of validation and execution logic
* Defensive programming against invalid SQL
* Modular structure for maintainability
* Clear CLI interface for usability

---

## Future Improvements

* Support JOIN queries
* Integrate real LLM API
* Improve SQL parsing robustness
* Add more comprehensive test coverage

---

## AI Usage Disclosure

This project made use of AI tools (OpenAI) to assist with development and documentation.

AI was used for:
* Explaining Python errors and debugging issues
* Clarifying system design and architecture
* Suggesting testing strategies and edge cases
* Improving clarity of presentation (PPT and scripts)

Author contributions:

All core implementation, including:

* Writing Python modules
* Designing system architecture
* Running tests and verifying outputs
