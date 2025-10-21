
# Prompt-to-SQL LLM Application

**Natural Language to SQL Query Translator using Llama 3, LangChain, and Streamlit**

---

## Overview

This project is an end-to-end Large Language Model (LLM) application that enables users to query a database using plain English rather than writing SQL statements.
The system leverages **Llama 3**, hosted on **Groq**, to translate English questions into valid SQL queries, which are then executed on a **SQLite** database. The results are displayed in real time through a **Streamlit** web interface.

The primary goal of this project is to simplify data exploration for non-technical users by bridging the gap between natural language and structured query language (SQL).

---

## Key Features

* Converts natural English text into SQL commands dynamically.
* Executes SQL queries on a local SQLite database and displays results instantly.
* Utilizes Groq’s Llama 3 model for accurate and efficient text-to-SQL conversion.
* Built with modular, maintainable code using LangChain.
* Lightweight and easy to set up locally.
* Extensible to other relational databases such as MySQL or PostgreSQL.

---

## Technology Stack

**Frontend:** Streamlit
**Language Model:** Llama 3 via Groq API
**Framework:** LangChain
**Database:** SQLite
**Environment Management:** Python 3.9+

---

## Project Structure

```
Prompt_To_SQL_Query/
│
├── app.py                # Main Streamlit application
├── database.py      # Script to create and populate the SQLite database
├── student.db            # SQLite database file
├── requirements.txt      # Dependencies list
└── .env                  # Contains the Groq API key
```

---

## Database Details

The project uses a simple database named `student.db` that contains a table `STUDENT` with the following columns:

* **NAME**: Student name
* **COURSE**: Course enrolled
* **SECTION**: Section identifier (A, B, C, etc.)
* **MARKS**: Numeric score obtained by the student

The database is pre-populated with 20 sample records across different courses such as Data Science, DevOps, Machine Learning, AI Engineering, and Cyber Security.

---

## How the Application Works

1. The user opens the Streamlit application and types a question in plain English, for example:
   “List all students from the Data Science course.”

2. The app sends this input to the Llama 3 model via the Groq API using LangChain’s `ChatGroq` interface.
   A prompt template instructs the model to behave as an SQL expert and return only the valid SQL query.

3. The model generates a clean SQL command, such as:
   `SELECT * FROM STUDENT WHERE COURSE = "Data Science";`

4. The generated SQL query is executed on the local SQLite database.

5. The result set is displayed directly on the Streamlit interface.

---

## Setup Instructions

### 1. Create and Activate a Virtual Environment

**Windows**

```
python -m venv venv
venv\Scripts\activate
```

**macOS / Linux**

```
python3 -m venv venv
source venv/bin/activate
```

---

### 2. Install Dependencies

Install all necessary libraries using:

```
pip install -r requirements.txt
```

If the requirements file is not available, install manually:

```
pip install streamlit langchain langchain-core langchain-groq python-dotenv sqlite-utils
```

---

### 3. Obtain a Groq API Key

1. Visit [https://console.groq.com](https://console.groq.com).
2. Create an account or log in.
3. Navigate to the “API Keys” section and generate a new key.
4. Copy the key and store it securely.

Create a `.env` file in your project root and add the following line:

```
GROQ_API_KEY=your_actual_groq_api_key_here
```

---

### 4. Initialize the Database

Before running the app, create the sample database by executing:

```
python student_setup.py
```

This will generate a `student.db` file containing a pre-populated `STUDENT` table.

---

### 5. Run the Streamlit Application

Start the application using:

```
streamlit run app.py
```

This will open the application in your default web browser.

---

## Example Usage

**User Query:**
How many students are enrolled in Data Science?

**Generated SQL:**
`SELECT COUNT(*) FROM STUDENT WHERE COURSE = "Data Science";`

**Output:**
Displays the count of Data Science students.

---


## Conclusion

This project demonstrates how modern LLMs can bridge human language and structured database systems, making data access more intuitive and inclusive.
By combining **Llama 3**, **LangChain**, and **Streamlit**, the application showcases an efficient pipeline for natural language–to–SQL translation that can be easily extended for real-world enterprise use cases such as business intelligence dashboards, analytics assistants, or voice-driven data exploration tools.

---

