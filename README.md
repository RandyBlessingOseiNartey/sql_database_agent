# AI Database Agent with LangChain (Chinook)

## 🚀 Title

**Ask Your Database in Plain English – LangChain SQL Agent with Chinook**

## ✨ Short Description

An AI-powered SQL agent built with **LangChain** that allows users to query the Chinook music store database using natural language. The agent automatically converts human questions into SQL queries, executes them on the database, and returns clear answers.

---

# 📌 Project Overview

This project demonstrates how to build an **AI agent capable of interacting with a relational database**. Instead of writing SQL manually, users can ask questions in plain English such as:

* "Which artist has the most tracks?"
* "How many customers are in the database?"
* "What are the top 5 most expensive tracks?"

The AI agent interprets the question, generates the appropriate SQL query, executes it against the **Chinook database**, and returns the result.

This project is ideal for learning:

* AI agents
* LangChain
* LLM tool usage
* AI + SQL integration
* Natural language database querying

---

# 🧠 How It Works

Architecture:

User Question
↓
LLM (LangChain Agent)
↓
Generates SQL Query
↓
Executes Query on Database
↓
Returns Answer to User

The agent uses built‑in **LangChain SQL tools** to:

* inspect database tables
* read schema
* generate valid SQL queries

---

# 🗂 Project Structure

```
sql-ai-agent/
│
├── Chinook.db
├── main.py
├── .env
├── pyproject.toml
└── README.md
```

---

# ⚙️ Installation

This project uses the **uv package manager**.

Install dependencies:

```bash
uv add langchain
uv add langchain-community
uv add langchain-google-genai
uv add sqlalchemy
uv add python-dotenv
```

---

# 🔑 Environment Variables

Create a `.env` file:

```
GOOGLE_API_KEY=your_api_key_here
```

---

# 🗄 Database Setup

This project uses the **Chinook sample SQLite database**, which represents a digital music store.

Tables include:

* Artist
* Album
* Track
* Customer
* Invoice
* InvoiceLine

The database file (`Chinook.db`) is already included in the project.


# 💬 Example Questions

You can ask the agent questions like:

* "How many customers are in the database?"
* "Which artist has the most albums?"
* "What are the most expensive tracks?"
* "Which country has the most customers?"

---

# 🧩 Technologies Used

* Python
* LangChain
* Google Gemini
* SQLAlchemy
* SQLite
* uv package manager

---

# 🎯 Learning Outcomes

This project demonstrates:

* Building AI agents
* Connecting LLMs to external tools
* Natural language to SQL translation
* Database querying using AI

It is a great **portfolio project for AI engineering and backend development roles.**

---

# 📜 License

This project is for educational purposes and uses the open-source **Chinook sample database**.

---

# ⭐ Future Improvements

Possible upgrades:

* Add a web interface (Streamlit or FastAPI)
* Add conversation memory
* Add query validation for safer SQL execution
* Support multiple databases

---

# 👨‍💻 Author

Built as part of an AI engineering learning project using LangChain.
