# AI SQL Assistant

AI SQL Assistant is a conversational application that converts natural language questions into executable SQL queries. It allows users to interact with relational databases using plain English and view structured query results instantly.

The system integrates a Large Language Model (LLM) with a SQLite database and a Streamlit-based user interface.

---

# Features

- Natural language to SQL conversion
- Chat-style conversational interface
- SQLite database support (.db, .sqlite, .sqlite3)
- Dynamic SQL execution
- Tabular result display using Pandas
- Upload custom SQLite database
- Basic SQL error handling

---

# Tech Stack

- Python
- Streamlit
- SQLite
- Pandas
- LLM API (Gemini / OpenAI)

---

# Project Structure
```bash
ai-sql-assistant/
│
├── app.py              # Streamlit frontend  
├── ai_to_sql.py        # Converts natural language to SQL  
├── execute_sql.py      # Executes SQL queries  
├── requirements.txt  
└── README.md  
```
---

# How It Works

1. The user enters a question in natural language.
2. The LLM converts the question into an SQL query.
3. The generated SQL is executed on the uploaded SQLite database.
4. Results are displayed in a structured table format.

---

# Installation

## 1. Clone the Repository

git clone <your-repository-link>  
cd ai-sql-assistant  

## 2. Create Virtual Environment (Recommended)

python -m venv venv  
venv\Scripts\activate  

## 3. Install Dependencies

pip install -r requirements.txt  

---

# Running the Application

streamlit run app.py  

The application will open in your browser at:

http://localhost:8501  

---

# Usage

1. Upload a SQLite database file (.db, .sqlite, .sqlite3).
2. Enter a natural language question such as:
   - List all customers from India
   - Top 5 customers by total spending
   - Total revenue by country
3. View the generated SQL and results.

---

# Example Queries (Chinook Database)

- Show all customers
- List albums and their artists
- Top 5 customers by total spending
- Which country generates the highest revenue?
- Total sales per genre

---

# Challenges Addressed

- Schema mismatch issues
- Preventing hallucinated column names
- Handling SQL execution errors
- Integrating LLM-generated queries with structured databases

---

## Application Preview

![App Screenshot](assets/1.png)

# Future Improvements

- Automatic schema detection and grounding
- SQL error correction using LLM feedback
- Query explanation in plain English
- CSV file ingestion support
- Query history and memory
- Export results as CSV

---

# Author
## Meghana S
