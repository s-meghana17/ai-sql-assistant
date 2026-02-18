import sqlite3
import pandas as pd

def run_sql_query(query, conn):
    cursor = conn.cursor()
    cursor.execute(query)

    rows = cursor.fetchall()
    columns = [desc[0] for desc in cursor.description]

    return pd.DataFrame(rows, columns=columns)
