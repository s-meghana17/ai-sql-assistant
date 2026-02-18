import streamlit as st
from ai_to_sql import get_sql_query
from execute_sql import run_sql_query
import matplotlib.pyplot as plt
import sqlite3
import tempfile

st.set_page_config(page_title="AI SQL Assistant", layout="wide")

st.title("⚡ ChatDB — Talk To Your Database")
st.caption("Powered by Gemini + SQLite")
uploaded_file = st.file_uploader(
    "Upload your SQLite database",
    type=["db", "sqlite", "sqlite3"]
)
conn = None

if uploaded_file is not None:
    temp_db = tempfile.NamedTemporaryFile(delete=False)
    temp_db.write(uploaded_file.read())
    temp_db.close()

    conn = sqlite3.connect(temp_db.name)
    st.success("Database uploaded successfully!")
# Create memory
if "history" not in st.session_state:
    st.session_state.history = []

# Chat input
user_input = st.chat_input("Ask your database...")

if user_input and conn:

    # Store user message
    st.session_state.history.append({
        "role": "user",
        "content": user_input
    })

    # Generate SQL
    sql_query = get_sql_query(user_input)

    # Execute query
    if conn:
        result = run_sql_query(sql_query, conn)
    else:
        st.warning("Please upload a database first.")


    # Store AI response
    st.session_state.history.append({
        "role": "assistant",
        "sql": sql_query,
        "result": result
    })


# Display chat history
for message in st.session_state.history:

    if message["role"] == "user":
        st.chat_message("user").write(message["content"])

    else:
        with st.chat_message("assistant"):
            st.write("**Generated SQL:**")
            st.code(message["sql"], language="sql")

            st.write("**Result:**")
            df = message["result"]

            st.dataframe(df)

            # AUTO CHART DETECTION
            if hasattr(df, "select_dtypes"):

                numeric_cols = df.select_dtypes(include=['number']).columns

                if len(numeric_cols) > 0 and len(df.columns) >= 2:

                    x_col = df.columns[0]
                    y_col = numeric_cols[0]

                    fig, ax = plt.subplots()
                    ax.bar(df[x_col], df[y_col])
                    ax.set_xlabel(x_col)
                    ax.set_ylabel(y_col)

                    st.pyplot(fig)

