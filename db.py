import sqlite3

def get_db_connection(db_path):
    conn = sqlite3.connect(db_path)
    return conn

def get_schema(connection):
    """
    Returns a text description of all tables and their columns in the SQLite database.
    Example Output:
    Table: customers
    - customer_id
    - customer_name
    - region

    Table: orders
    - order_id
    - customer_id
    - product
    - total_amount
    """
    cursor = connection.cursor()
    # Get list of tables
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%';")
    tables = [row[0] for row in cursor.fetchall()]

    schema_lines = []
    for table in tables:
        schema_lines.append(f"Table: {table}")
        cursor.execute(f"PRAGMA table_info({table});")
        columns = [row[1] for row in cursor.fetchall()]
        for col in columns:
            schema_lines.append(f"- {col}")
        schema_lines.append("")  # Add a blank line between tables

    return "\n".join(schema_lines).strip()

def execute_query(connection, query) -> list[dict]:
    """
    Executes a SQL query and returns the results as a list of dictionaries.
    Example Output:
    [
        {"customer_id": 1, "customer_name": "John Doe", "region": "USA"},
        {"customer_id": 2, "customer_name": "Jane Smith", "region": "Canada"},
    ]
    """
    cursor = connection.cursor()
    cursor.execute(query)
    columns = [col[0] for col in cursor.description]
    rows = cursor.fetchall()
    return [dict(zip(columns, row)) for row in rows]








