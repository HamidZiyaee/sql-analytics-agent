from agent import run_sql_agent
from db import get_db_connection, get_schema

db_path = "data/sales/chinook.db"


def main():
    print("Ask a question about your database, or type 'exit' to quit.")
    while True:
        question = input("Your question: ")
        if question.strip().lower() in {"exit", "quit"}:
            print("Goodbye!")
            break
        if not question.strip():
            print("Please enter a question or type 'exit' to quit.")
            continue
        summary = run_sql_agent(question, db_path)
        print("\n=== ANSWER ===")
        print(summary)
        print("="*20)


if __name__ == "__main__":
    main()
