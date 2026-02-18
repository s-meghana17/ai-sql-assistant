from google import genai

import os

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))



def get_sql_query(question):

    prompt = f"""
You are a senior data engineer.

Convert the user's question into a VALID SQLite SQL query.

DATABASE SCHEMA:

customers(id, name, email)
orders(id, customer_id, amount, date)

STRICT RULES:
- Output ONLY SQL
- No explanation
- No markdown
- No text before or after
- Must work in SQLite
- Use JOIN when needed

User Question:
{question}
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    query = response.text.strip()

    query = query.replace("```sql", "").replace("```", "")

    return query

