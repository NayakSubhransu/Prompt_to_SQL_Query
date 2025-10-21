import os
import sqlite3
import streamlit as st

from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser


# Function to generate SQL query from a natural language question
def generate_sql_from_text(user_text):
    """
    Converts user-entered English text into an equivalent SQL command.
    Uses the Llama3 model hosted on Groq for text-to-SQL generation.
    """

    # Define a structured prompt for the model
    prompt_template = ChatPromptTemplate.from_template("""
        You are an SQL expert. Your task is to translate English questions into
        proper SQL queries. The database table is named STUDENT and includes
        these columns: NAME, COURSE, SECTION, MARKS.

        Example 1:
        Q: How many total records exist?
        A: SELECT COUNT(*) FROM STUDENT;

        Example 2:
        Q: Show students enrolled in the Data Science course.
        A: SELECT * FROM STUDENT WHERE COURSE = "Data Science";

        Output must contain only the SQL statement (no ``` or extra text).
        Now, create an SQL query for: {user_text}
    """)

    # Initialize Llama model from Groq
    llm_model = ChatGroq(
        groq_api_key=os.environ.get("GROQ_API_KEY"),
        model_name="llama3-8b-8192"
    )

    # Combine prompt → model → output parser into a chain
    chain = prompt_template | llm_model | StrOutputParser()

    # Execute the chain with user input
    sql_output = chain.invoke({"user_text": user_text})

    return sql_output


# Function to execute SQL and return results
def execute_sql_query(sql_command):
    """Runs the generated SQL query against the local student database."""
    db_path = "student.db"
    with sqlite3.connect(db_path) as conn:
        cursor = conn.execute(sql_command)
        return cursor.fetchall()


# Streamlit app entry point
def main():
    st.set_page_config(page_title="Text → SQL Translator")
    st.title("🔍 Natural Language to SQL App")

    user_text = st.text_input("Enter your question:")
    run_btn = st.button("Generate & Run")

    if run_btn:
        sql_query = generate_sql_from_text(user_text)
        results = execute_sql_query(sql_query)

        st.subheader(f"Executed SQL Query:")
        st.code(sql_query, language="sql")

        if results:
            st.success("✅ Query executed successfully. Results:")
            for row in results:
                st.write(row)
        else:
            st.warning("⚠️ No records found for this query.")


if __name__ == "__main__":
    main()
