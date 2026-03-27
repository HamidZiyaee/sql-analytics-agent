# SQL Analytics Agent

An LLM-powered analytics assistant that turns natural-language questions into executable SQL, runs the query against a SQLite database, and returns a concise business-friendly answer.

This project demonstrates practical AI engineering beyond prompt-only demos: schema introspection, constrained SQL generation, safe query execution, structured result handling, and answer summarization in a simple end-to-end CLI workflow.

## Why This Project Stands Out

- Built an end-to-end AI workflow, not just a single LLM call.
- Grounds SQL generation in the live database schema to reduce hallucinations.
- Converts raw database rows into structured JSON before summarization.
- Separates concerns cleanly across database access, prompts, agent logic, and app entrypoint.
- Uses a real relational dataset (`Chinook`) with multiple related business tables.

## What It Does

Given a question like:

```text
How many customers are there in the database?
```

the agent:

1. Connects to the SQLite database.
2. Extracts the live schema from the database itself.
3. Prompts an LLM to generate valid SQLite SQL.
4. Executes the generated SQL.
5. Summarizes the results in plain English.

Verified example:

```text
SQL: SELECT COUNT(*) FROM customers;
There are 59 customers in the database.
```

## Architecture

```text
User Question
    -> Schema Extraction from SQLite
    -> Prompted SQL Generation with OpenAI
    -> SQL Execution
    -> JSON Result Serialization
    -> Natural-Language Summary
```

### Project Structure

```text
app.py        # CLI entrypoint
agent.py      # LLM orchestration: SQL generation + summarization
db.py         # SQLite connection, schema extraction, query execution
prompts.py    # Reusable prompt templates
data/sales/   # SQLite database assets
```

## Tech Stack

- Python 3.11+
- SQLite
- LangChain OpenAI integration
- OpenAI `gpt-4o-mini`
- `python-dotenv`
- `uv` for dependency management

## Database Coverage

The current database includes relational tables such as:

`albums`, `artists`, `customers`, `employees`, `genres`, `invoice_items`, `invoices`, `media_types`, `playlist_track`, `playlists`, and `tracks`.

This makes the project useful for demonstrating:

- joins across business entities
- aggregate analytics
- customer and revenue questions
- schema-aware LLM reasoning

## Key Engineering Decisions

### 1. Schema-Aware Prompting

Instead of asking the model to guess table and column names, the app extracts the schema from SQLite metadata and injects it into the SQL-generation prompt. This improves correctness and makes the system more robust on real databases.

### 2. Structured Query Results

Query rows are converted into dictionaries before being passed to the summarizer. That gives the LLM labeled fields instead of unlabeled tuples, which makes summaries cleaner and easier to trust.

### 3. Clean Separation of Responsibilities

- `db.py` handles database concerns
- `agent.py` handles LLM orchestration
- `prompts.py` holds reusable prompt definitions
- `app.py` keeps the interface minimal

This separation makes the project easier to test, refactor, and extend into a web app or API.

## Setup

### 1. Create environment and install dependencies

```bash
uv sync
```

### 2. Add environment variables

Create a `.env` file with:

```env
OPENAI_API_KEY=your_api_key_here
```

### 3. Run the app

```bash
uv run python app.py
```

## Example Questions

- How many customers are there in the database?
- Which artists have the most albums?
- What are the top 5 invoices by total amount?
- Which genres appear most often in the track catalog?
- How many invoices were generated per country?

## Current Limitations

- No SQL validation or guardrails beyond prompt instructions
- No retry loop for failed SQL generation
- CLI-only interface
- Minimal automated testing


## Takeaway

This is a compact but meaningful AI application that demonstrates how to combine LLM reasoning with database systems to answer analytical questions end to end. It highlights applied prompt engineering, data-tool integration, and practical Python architecture in one project.
