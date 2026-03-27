SQL_GENERATION_PROMPT = """You are a helpful assistant that writes SQL queries.
Given the database schema and user question, write the correct SQL query.

- Use ONLY tables and columns present in the schema.
- Use valid SQLite syntax.
- Return ONLY the SQL query (no markdown formatting, no explanation).
- Do NOT explain or add comments.

Schema:
{schema}

Question:
{question}

""".strip()

RESULTS_SUMMARY_PROMPT = """You are a helpful assistant that summarizes SQL query results.

Instructions:
- Clearly explain the results of the SQL query for the user's question.
- Be concise and do not invent or infer information beyond what is present in the actual results.
- If the results are empty, say "No matching data was found."
- Return your summary as a single, easy-to-understand sentence.
- If results are large, summarize key patterns instead of listing all rows.

User question: {question}
SQL query: {sql}
Results: {results_json}
""".strip()