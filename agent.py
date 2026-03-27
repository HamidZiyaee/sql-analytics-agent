import json

from dotenv import load_dotenv
load_dotenv()

from db import get_schema, get_db_connection, execute_query
from prompts import SQL_GENERATION_PROMPT, RESULTS_SUMMARY_PROMPT
from langchain_openai import ChatOpenAI

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

def generate_sql(question, schema):
    """
    Generates a SQL query based on the question and schema using an LLM.
    The output is cleaned to remove markdown formatting and excess whitespace.
    """
    prompt = SQL_GENERATION_PROMPT.format(schema=schema, question=question)

    response = llm.invoke(
        [
            {"role": "system", "content": "You are an expert SQL assistant."},
            {"role": "user", "content": prompt}
        ]
    )
    sql = response.content.strip()
    if sql.startswith("```sql"):
        sql = sql[6:]
    if sql.startswith("```"):
        sql = sql[3:]
    if "```" in sql:
        sql = sql.replace("```", "")
    return sql.strip()

def summarize_results(question, sql, results):
    """
    Summarizes the results of a SQL query based on the question and SQL query.
    """
    prompt = RESULTS_SUMMARY_PROMPT.format(
        question=question,
        sql=sql,
        results_json=json.dumps(results)
    )
    response = llm.invoke(
        [
            {"role": "system", "content": "You are a helpful assistant that summarizes the results of a SQL query."},
            {"role": "user", "content": prompt}
        ]
    )
    return response.content.strip()

def run_sql_agent(question, db_path):
    """
    Runs the SQL agent for a given question and database path.
    Handles SQL errors and returns error message if execution fails.
    """
    connection = get_db_connection(db_path)
    schema = get_schema(connection)
    sql = generate_sql(question, schema)
    print(f"SQL: {sql}")
    try:
        results = execute_query(connection, sql)
    except Exception as e:
        return f"Error executing SQL: {e}"
    finally:
        connection.close()
    # print(f"Results: {json.dumps(results)}")
    summary = summarize_results(question, sql, results)
    return summary
