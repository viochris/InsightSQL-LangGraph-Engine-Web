# 📊 InsightSQL (LangGraph Reasoning Engine)

![Python](https://img.shields.io/badge/Python-3.11%2B-blue?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)
![LangGraph](https://img.shields.io/badge/LangGraph-Reasoning-blueviolet?logo=graph&logoColor=white)
![Google Gemini](https://img.shields.io/badge/Gemini%203.5%20Flash-8E75B2?logo=google&logoColor=white)
![SQLite](https://img.shields.io/badge/Database-SQLite-003B57?logo=sqlite&logoColor=white)
![Status](https://img.shields.io/badge/Status-Active-success)
[![Live Demo](https://img.shields.io/badge/Live%20Demo-Streamlit-FF4B4B?logo=streamlit&logoColor=white)](https://insightsql-langgraph-engine-web.streamlit.app/)

## 📌 Overview
**InsightSQL** is a next-generation AI Data Analyst powered by **Google's Gemini 3.5 Flash** and built upon the **LangGraph** architecture.

Unlike standard chatbots that guess answers, InsightSQL utilizes a **Graph-Based Reasoning Engine**. A graph, in this context, is a workflow made of steps that can point back to earlier steps. InsightSQL treats data analysis as a cyclic workflow: checking the schema, generating precise SQL, executing queries, and inspecting results. If an error occurs, the graph allows the agent to "loop back" and correct its own SQL syntax before presenting the final answer, which gives it a level of precision that a one-way chain cannot match.

SQL (Structured Query Language) is the language that databases understand. Normally, getting an answer out of a database means knowing the table and column names and writing a query in exactly the right syntax. InsightSQL puts an **AI agent** between the user and the database. An agent is a language model that can use tools. Here the tools let it look at the database, run queries, and read the results. The model decides which tool to use at each step, following the **ReAct** pattern (Reason and Act), until it can write the final answer.

Compared with the basic version of the project, this engine adds three things: **conversation memory** for follow-up questions, a **language preference** with strict output rules, and a **reasoning trace** that shows every step the agent took.

> 🔗 **Try it live:** [InsightSQL LangGraph Engine on Streamlit Cloud](https://insightsql-langgraph-engine-web.streamlit.app/). You will need your own Google Gemini API key.

### ✨ At a Glance
* 🧠 **Cyclic reasoning.** A LangGraph ReAct agent loops between thinking and using SQL tools until it has the answer.
* 👁️ **Reasoning trace.** Every tool call and its raw result can be opened in an expander under the answer.
* 💬 **Follow-up questions work.** The agent receives the earlier questions and answers, so it can handle "and for the other style?".
* 🌐 **Strict language control.** Choose English or Indonesian, and the final answer follows the setting, whatever the language of the question.
* 🧹 **Two reset modes.** Clear only the conversation, or reset the whole system.

---

## ✨ Key Features

### 🧠 LangGraph Reasoning Engine
Using `langgraph.prebuilt.create_react_agent`, the system navigates a structured cognitive cycle. The agent is given four tools from LangChain's `SQLDatabaseToolkit`: `sql_db_list_tables`, `sql_db_schema`, `sql_db_query`, and `sql_db_query_checker`. The instructions that the agent receives set a clear working order:
1.  **Plan:** Always start by checking the list of tables, then check the schema of the relevant table.
2.  **Execute:** Construct a syntactically correct SQL query and run it with `sql_db_query` against the SQLite database.
3.  **Verify:** Observe the output. If the query fails, check the query and try again.
4.  **Synthesize:** Translate the raw data into an answer, with context and reasoning and not just numbers, in the requested language.

The instructions also forbid statements that change data (`INSERT`, `UPDATE`, `DELETE`). The model is `gemini-3.5-flash` with a temperature of `0.3`. Temperature controls how much randomness the model uses when it writes, and a low value keeps the generated SQL consistent.

### 👁️ "Glass Box" Transparency
* **View Reasoning Trace:** Under each new answer, an expander called **"👁️ View Reasoning Trace"** lets users open the agent's work. Nothing is hidden "under the hood."
* **What the trace contains:** For every tool call, it shows "🤖 AI Action" with the tool name and its arguments. For every result, it shows "🛠️ Tool Observation" with the raw data that came back from the database, cut to the first 1000 characters if it is very long. If the model writes a plain-text thought between steps, it appears as "🤔 AI Thought". The trace ends with a "🏁 FINAL ANSWER" in a green box.
* **While it works:** A spinner with the text "Executing reasoning workflow..." tells the user that the graph is busy. The trace and the answer appear together once the agent has finished.

### 🌐 Multilingual Intelligence
* **Dual Language Support:** Seamlessly switch between **English** and **Indonesian** via the sidebar.
* **Strict Output Logic:** The system prompt enforces a critical logic layer. Even if you ask in Indonesian, if the setting is "English", the Agent translates the final business insight into English automatically (and the other way around). The same rule applies to casual messages such as greetings, which are also answered in the selected language.
* **Live Switching:** Changing the language rebuilds the agent with the new instructions. The chat on the screen and the database connection stay in place.

### 💬 Conversation Memory
The graph itself does not remember anything between runs. The app supplies the memory instead. Each time a question is asked, the whole chat so far, meaning every earlier question and final answer, is converted into LangChain messages and sent to the agent together with the new question. This is why a follow-up question can refer to the previous answer. The tool calls of earlier questions are not included, only the questions and the final answers.

### 🛡️ Robust State Management
* **Persistent Memory:** The AI manages conversation context within the active session (`st.session_state`).
* **Dual Reset Modes:**
    * `🧹 Clear Conversation`: Clears the UI and **resets the Agent's memory** to start a fresh topic. The database connection remains active, but the AI forgets the previous context.
    * `🔄 Full System Reset`: Performs a "Hard Reset", wiping the chat and the memory, removing the agent, and disconnecting the database. The AI model is created again from the key that is still in the sidebar, and the database must be connected again.
* **API Key Protection:** Entering a different API key performs the same hard reset, so everything is created again with the new key.

### 🧯 Layered Error Handling
Errors are caught in four places, and each shows a friendly message instead of a crash:
* **While creating the AI model:** an invalid API key, a model that the key cannot access, a network problem, or any other failure.
* **While connecting to the database:** a missing database file, an invalid database address, an operational error such as an unreadable file, or any other connection failure.
* **While building the agent:** a toolkit problem, a model problem, an outdated `langgraph` version, an API access error, or any other failure.
* **While answering a question:** an exceeded API quota (`429`), an invalid API key, a parsing error in the model output, a failed SQL query, or any other error, which is shown together with its technical details.
* **Guard Messages:** If the API key is missing, the database is not connected, or the agent is not ready, the app tells the user what to do. Successes and short notices are shown as toast notifications, which are small pop-up messages.

### 📖 Built-in Help
A collapsible **"📚 How To Use"** panel with four steps and a Pro Tip about switching languages, and an **"❓ FAQ (Frequently Asked Questions)"** panel with five questions, sit in the sidebar above a footer with the author name and LinkedIn and email links.

---

## 🎯 Context & Problem Statement

InsightSQL is built around a common situation: the answer a person needs is sitting in a database, but getting it out requires skills that many people do not have. Several things make that harder than it needs to be. Each one below describes a real friction point that the app is designed around, and the sections after it explain how the app answers each of them.

### 🗄️ The Problems
1. **Querying a database requires knowing SQL.** A manager, an analyst, or a student who only wants to know "how many casual dresses are there" must either learn SQL or ask someone else to run the query.
2. **AI answers are hard to trust without a trail.** A fluent sentence does not show which queries were run or which data came back, so the reader cannot check it.
3. **Generated queries can fail.** A language model can write SQL with a wrong column name or a syntax mistake. A tool that simply stops at the first error is frustrating to use.
4. **Real analysis needs follow-up questions.** People rarely ask a single question. They ask "and for the other style?" and expect the assistant to remember what was discussed.
5. **People ask questions in one language and want answers in another.** A user may think in Indonesian but need the report in English, or the other way around.

### 💡 The Solution
Each of them maps onto a part of the application:
1. 💬 **Addressing the SQL barrier.** The user types a question in natural language, and the agent explores the database, writes the SQL, runs it, and reports the result in plain words.
2. 👁️ **Addressing trust.** The reasoning trace shows every tool call, its arguments, and the raw result, so any answer can be checked against its evidence.
3. 🔁 **Addressing failed queries.** The graph is cyclic. When a query returns an error, the agent reads it and loops back to write a corrected query.
4. 🧠 **Addressing follow-up questions.** The app sends the earlier questions and answers to the agent with every new question, so the conversation keeps its context.
5. 🌐 **Addressing the language gap.** A language preference and a strict language rule in the instructions make the final answer follow the chosen language.

### 🧩 Problem, Solution, and Where It Lives in the Code

| Problem | How InsightSQL addresses it | Where to find it |
| :--- | :--- | :--- |
| SQL knowledge is required | Natural language to SQL with a LangGraph ReAct agent | Agent initialization (section 4) and chat execution (section 5) in `app.py` |
| Answers are hard to trust | Reasoning trace expander with tool calls and observations | Chat execution (section 5) in `app.py` |
| Queries can fail | Cyclic graph and a rule to check the query and try again | System prompt in section 4 of `app.py` |
| Follow-ups need context | Chat history converted to messages and sent on every question | Chat execution (section 5) in `app.py` |
| Language gap | Language preference and strict output rules | `chosen_language` in `app.py` and `change_on_lan` in `function.py` |

### 🧭 Why This App Was Built
The goal of InsightSQL is to let anyone ask questions about the data in a database without learning SQL, while keeping the AI's work visible and checkable. This version is the more advanced, graph-based engine of the project. It keeps the conversation context for follow-up questions, follows a language preference strictly, and lets the user inspect every step through the reasoning trace.

It is a sibling of the basic [InsightSQL-Simple](https://github.com/viochris/InsightSQL-Simple) version, which uses the standard LangChain SQL agent with no memory and no language setting. The limitations below explain where this engine still has room to grow.

---

## 🛠️ Tech Stack
* **LLM:** Google Gemini 3.5 Flash (`gemini-3.5-flash`, via `ChatGoogleGenerativeAI`).
* **Framework:** Streamlit (Frontend).
* **Orchestration:** LangGraph (Cyclic ReAct Agent).
* **Database Tools:** SQLDatabaseToolkit (LangChain Community).
* **Database:** SQLite (via SQLAlchemy).

### 🧩 Component Roles
The table below lists each part of the app, the tool used for it, and what that tool is responsible for.

| Layer | Tool | Role |
| :--- | :--- | :--- |
| **Frontend & state** | Streamlit (`st.session_state`, sidebar, chat UI, expanders, toasts, spinner) | Page layout, API key and language inputs, buttons, chat display, and the in-session memory for messages, the model, the toolkit, and the agent |
| **LLM** | `ChatGoogleGenerativeAI` with `gemini-3.5-flash` | Decides each step, writes the SQL, and writes the final answer |
| **Database access** | `SQLDatabase` over SQLAlchemy, with SQLite | Opens `dresses.db` in read-only mode, reads its structure, and runs queries |
| **Toolkit** | `SQLDatabaseToolkit` | Provides the four tools: list tables, read schema, run a query, and check a query |
| **Agent graph** | `langgraph.prebuilt.create_react_agent` | Runs the think, act, observe loop with the system prompt |
| **Messages** | `HumanMessage` and `AIMessage` from `langchain_core` | Carry the earlier conversation into the graph |
| **Helpers** | `function.py` | Session state setup and the callbacks for the reset buttons, the API key change, and the language change |

---

## 🚀 How It Works
1.  **Configuration:** The user enters a Google Gemini API Key and selects the response language.
2.  **Connect:** The user clicks **Connect to Database**. The app opens the SQLite file, builds the SQL toolkit, and builds the LangGraph agent.
3.  **Ask:** The user types a question in the chat box.
4.  **Reason:** The agent lists the tables, reads the schema, writes SQL, runs it, and loops back if there is an error.
5.  **Answer:** The final answer appears in the selected language, with the reasoning trace available in an expander.

### 🔎 The Workflow in Detail
**Preparing the system**
1.  **Model.** As soon as an API key is entered, the app creates the `gemini-3.5-flash` model once and shows a toast that the AI engine is ready. Until a key exists, a warning asks for it.
2.  **Connection.** When the user clicks **Connect to Database**, the app first checks that `dresses.db` exists, then opens it in read-only mode and builds the `SQLDatabaseToolkit`. A toast confirms the connection. If the system is already connected, a toast says so. If the key is missing, a toast asks for it.
3.  **Agent.** Once both the model and the toolkit exist, the app takes the four tools from the toolkit, fills the system prompt with the chosen language, and creates the agent with `create_react_agent`.

**Answering a question**
1.  **Guards.** If the model, the toolkit, or the agent is missing, the app shows a warning and stops.
2.  **History.** The app turns the whole chat, including the new question, into a list of messages and remembers how long that list is.
3.  **Graph run.** The agent receives the messages and loops. The model chooses a tool, the tool runs, the model reads the observation, and this repeats until the model writes the final answer. A spinner is shown during this time.
4.  **Trace.** Only the messages that were added during this run are shown in the **View Reasoning Trace** expander.
5.  **Answer.** The text of the last message is cleaned of the "Final Answer:" prefix and shown in the chat. It is also saved in the chat history, so the next question can use it.

### 🔄 Application Flowchart

```mermaid
flowchart TD
    A["User enters API key and picks the response language (sidebar)"] --> B["Gemini 3.5 Flash model is created"]
    B --> C["Click Connect to Database"]
    C --> D["Check that dresses.db exists, open it read-only, and build the SQL toolkit"]
    D --> E["Build LangGraph ReAct agent with four SQL tools and the language-aware prompt"]
    E --> F["User asks a question in the chat"]
    F --> G["App sends the whole chat history plus the new question to the graph"]
    G --> H["Model decides: list tables, read schema, or run SQL"]
    H --> I["Tool runs and returns an observation"]
    I --> J{"Final answer ready?"}
    J -- "No, loop back" --> H
    J -- "Yes" --> K["Final answer in the selected language"]
    K --> L["Answer shown, reasoning trace added, answer saved in the chat history"]
    L --> F
```

### 🧭 Interface Walkthrough
The page uses a centered layout with the sidebar expanded. The browser tab is titled "InsightSQL | LangGraph Engine", and the page heading reads "🕸️ InsightSQL: LangGraph Reasoning".

**Sidebar (⚙️ Page Configuration)**
* **🔑 Google API Key:** A password field with a help tooltip. Changing the key resets the whole system.
* **🌐 Language Preference:** A drop-down with English (the default) and Indonesian.
* **🧹 Clear Conversation:** Clears the chat and the agent's memory and keeps the database connection.
* **🔄 Full System Reset:** The red main button. It wipes the chat and the memory, removes the agent, and disconnects the database.
* **🚀 Connect to Database:** Opens the SQLite file and builds the toolkit and the agent.
* **📚 How To Use and ❓ FAQ:** Two collapsible panels. The guide lists four steps and a Pro Tip about switching languages. The FAQ answers five questions about modifying the database, switching to your own database, why answers take a few seconds, whether data is sent to Google, and changing the language in the middle of a conversation.
* **Footer:** The author name, a "Powered by Google Gemini" line, and LinkedIn and email links.

**Main area**
* **Heading and introduction:** The title, the tagline "Transparent Reasoning. Data-Driven Answers.", and a short explanation of the graph-based reasoning process.
* **Warning banners:** While no API key is entered, a warning asks for it. While the database is not connected, a second warning asks the user to click **Connect to Database**.
* **Chat area:** Earlier questions and answers, the chat box "Ask a question about your data...", and, for a new question, a spinner followed by the answer and the **View Reasoning Trace** expander.

### 🔁 Session Behavior Worth Knowing
* The chat, the model, the toolkit, and the agent live in Streamlit session state, which is the temporary memory that Streamlit keeps for one open browser tab. Refreshing the page wipes all of it, and the database must be connected again.
* The memory of the agent is the chat on the screen. This is why **Clear Conversation** makes the AI forget the earlier context, and why a longer chat means that more text is sent to the model with each new question.
* Changing the **language** rebuilds the agent when the next question runs. The chat is kept, and the next answer follows the new language.
* **Full System Reset** and changing the **API key** both remove the toolkit and the agent. After either one, click **Connect to Database** again.
* The reasoning trace belongs to the answer that was just produced. It is not saved in the chat history, so after the next interaction only the latest answer still has its trace.

---

## 📦 Installation & Usage

### 📋 Prerequisites
* **Python** 3.11 or newer. The pinned versions of Streamlit, LangChain, and LangGraph in `requirements.txt` require it.
* **Package Manager** pip
* A **Google Gemini API Key** (subject to the quota limits of your Google account or plan)
* A **SQLite database file** (the demo uses `dresses.db`)
* An internet connection, since the app calls the Gemini API

### 🛠️ Setup

1.  **Clone the Repository**
    ```bash
    git clone https://github.com/viochris/InsightSQL-LangGraph-Engine-Web.git
    cd InsightSQL-LangGraph-Engine-Web
    ```

2.  **Install Dependencies**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Setup Your Database**
    The system uses **SQLAlchemy**, so the connection address in the code can point to databases other than SQLite.

    * **Option A: SQLite (Default)**
        * Place your `.db` file (e.g., `dresses.db`) in the project root folder.
        * If using a custom filename, open `app.py`, find the database connection section, and change the filename in both places:
            ```python
            if not os.path.exists("my_filename.db"):
                raise FileNotFoundError("my_filename.db was not found in the project folder.")
            db = SQLDatabase.from_uri("sqlite:///file:my_filename.db?mode=ro&uri=true")
            ```

    * **Option B: External Databases (MySQL / PostgreSQL)**
        * Open `app.py` and replace the connection URI with your server credentials:
            ```python
            # For MySQL
            db = SQLDatabase.from_uri("mysql+pymysql://username:password@host:port/database_name")

            # For PostgreSQL
            db = SQLDatabase.from_uri("postgresql+psycopg2://username:password@host:port/database_name")
            ```
        * *Note: Ensure you have installed the necessary drivers (e.g., `pip install pymysql` or `psycopg2`) in your environment. These drivers are not part of `requirements.txt`, and the demo and screenshots use SQLite.*
        * *Note: The file check and the read-only mode (`mode=ro`) belong to the SQLite connection only. For MySQL and PostgreSQL, remove the file check and use a database account that has read permission only.*

4.  **Run the Application**
    ```bash
    streamlit run app.py
    ```

> ℹ️ **Note:** `requirements.txt` pins the package versions (Streamlit 1.68.0, LangChain 1.6.0, LangGraph 1.3.3, `langchain-google-genai` 4.6.0, and others), so installations are reproducible. Keep these versions. `create_react_agent` from `langgraph.prebuilt` is deprecated in LangGraph 1.0 and newer (it moved to `langchain.agents` as `create_agent`) and is announced for removal in LangGraph 2.0. With the pinned LangGraph 1.3.3 the agent still works, but the terminal where Streamlit runs prints a deprecation warning, and a newer LangGraph release can stop working with this code. The database path is relative, so start the app from the project folder, and keep `app.py` and `function.py` in the same folder.

> 💡 **Tip:** A virtual environment is recommended to avoid dependency conflicts (`python -m venv venv`, then activate it before running `pip install`).

### 🗂️ Project Structure

```text
InsightSQL-LangGraph-Engine-Web/
├── app.py                # Main Streamlit app: UI, model, database connection, LangGraph agent, chat, trace
├── function.py           # Helpers: session state, reset and change callbacks
├── requirements.txt      # Python dependencies
├── dresses.db            # Sample SQLite database used by the demo
├── assets/               # Screenshots used in this README
│   ├── home_ui.png
│   ├── thinking_process.png
│   ├── reasoning_thought_process.png
│   └── result.png
└── README.md
```

### 🚀 Usage Guide

1.  **Configuration (Sidebar):**
    * Enter your **Google Gemini API Key** (Required).
    * Select your **Language Preference** (English/Indonesian).
2.  **Connect:**
    * Click **"🚀 Connect to Database"**.
    * This initializes the `SQLDatabaseToolkit` and builds the LangGraph Agent.
3.  **Query:**
    * Type your question naturally (e.g., *"Show me the top 3 most expensive dresses"* or *"Berapa rata-rata rating untuk style casual?"*).
    * **Pro Tip:** You can switch languages in the sidebar mid-conversation, and the Agent will adapt on the next question without needing a reset.
4.  **Manage:**
    * Use **"👁️ View Reasoning Trace"** to verify the SQL query used.
    * Use **"🧹 Clear Conversation"** to declutter the screen and start a new analysis topic (Note: AI forgets previous context, but the **Database connection remains active**).
    * Use **"🔄 Full System Reset"** if you change API keys, switch databases, or encounter a system error. Then click **Connect to Database** again.

---

## 💡 Best Practices & FAQ

* **How do I check the SQL that was used?**
    Open **View Reasoning Trace** under the answer. The `sql_db_query` call shows the full query in its arguments, and the observation below it shows the raw rows that the database returned.

* **Can I ask follow-up questions?**
    Yes. The agent receives the earlier questions and answers, so questions such as "and for the cute style?" work. Use **Clear Conversation** when you change the topic, because a long chat means more text is sent with each question.

* **Can this agent modify my database?**
    The agent is told never to run statements that change data, and the demo also opens the SQLite database in read-only mode, so SQLite rejects any attempt to write. This protection applies to the SQLite connection only. If you connect MySQL or PostgreSQL, use a database account that has read permission only.

* **Is my data sent to Google?**
    The model receives the table definitions, which include a few sample rows (3 by default), and the rows that your queries return. It also receives your questions and its own earlier answers. Your whole database is not uploaded, but this text is sent to Google's API, so avoid connecting data that must not leave your control.

* **Why does it take a few seconds to respond?**
    The agent works in a loop. It lists the tables, reads the schema, writes and runs the SQL, and may loop back to fix an error before it answers. Each step is a call to the model.

* **What happens if I ask something that is not about the data, such as a greeting?**
    The agent answers in the selected language, without using a tool.

* **What do I do after a Full System Reset?**
    The AI model is created again from the key that is still in the sidebar. Click **Connect to Database** to rebuild the connection and the agent.

---

## 📷 Gallery

This gallery shows the app in four screenshots, from the landing page to the final answer. Each image has a short explanation of what it shows, what it is for, and what is happening in it.

### 1. Landing Interface
![Home UI](assets/home_ui.png)
This is the screen right after the app opens, before an API key is entered. The sidebar shows the **Page Configuration** section with an empty **Google API Key** field, the **Language Preference** drop-down set to English, and the three buttons **Clear Conversation**, the red **Full System Reset**, and **Connect to Database**. The main area shows the title "InsightSQL: LangGraph Reasoning" with a spider web icon, the tagline "Transparent Reasoning. Data-Driven Answers.", and an introduction that explains the structured reasoning process and tells users to open the **View Reasoning Trace** expander under each answer to review how the AI analyzed, queried, and verified the results. The chat box waits at the bottom with the hint "Ask a question about your data...". Users configure everything they need from the sidebar.

### 2. Real-Time Execution (Thinking Process)
![Thinking Process](assets/thinking_process.png)
This screenshot shows the moment after a question was sent. The user asked in Indonesian how many dresses are of the casual type. While the graph is working, a spinner with the text "Executing reasoning workflow..." tells the user that the agent is busy planning and querying in the background. The answer and the reasoning trace appear when the run is finished.

### 3. Transparent Reasoning (The "Glass Box")
![Reasoning Trace](assets/reasoning_thought_process.png)
This is the **View Reasoning Trace** expander opened. It shows the agent's work in order. First, "AI Action: Invoking tool `sql_db_list_tables`" with empty arguments, followed by a "Tool Observation" that lists the table `dresses`. Next, "AI Action: Invoking tool `sql_db_schema`" with the argument `{'table_names': 'dresses'}`, followed by an observation that starts with the `CREATE TABLE dresses` definition and its columns. The trace continues below this view with the remaining steps, such as the SQL query itself. This is where users can verify which tools were used and what data came back.

### 4. Final Business Insight
![Result](assets/result.png)
This is the finished answer. The user asked in Indonesian how many dresses are of the casual type, and the **View Reasoning Trace** expander sits closed above the answer. The answer says that there are 232 dresses with a "casual" style in the database. It is written in English because the language preference was set to English, which shows the strict language rule at work: the answer follows the setting and not the language of the question.

---

## ⚠️ System Limitations

### 🏗️ Architectural Limitations
* **Session volatility.** The chat, the model, the toolkit, and the agent live in memory (Streamlit session state). Refreshing the browser clears them, and the database must be connected again.
* **Memory is the visible chat.** The agent remembers only what is in the chat on the screen. Clearing the conversation erases the memory, and a long conversation sends more text to the model with every question. Earlier tool calls and raw results are not part of that memory, only the questions and the final answers.
* **The trace appears after the run.** The reasoning trace is built when the agent has finished, so the user cannot watch the steps while they happen. Each tool result in the trace is also cut to the first 1000 characters, and a plain-text thought that comes with a tool call is not displayed. The trace is not stored in the chat history, so only the latest answer keeps it.
* **Agent overhead.** The agent can take several reasoning steps and several model calls for one question. This makes answers slower and uses more API quota than a single direct query would.
* **Read-only access.** The agent is told never to run statements that change data, and the SQLite connection is opened in read-only mode (`mode=ro`), so SQLite rejects any attempt to write. The agent can still read every table in the file, so connect only a database that you are comfortable sharing with the model. If you switch to MySQL or PostgreSQL, the read-only mode no longer applies, so use a read-only database account.
* **Database format and location.** The demo is set up for **SQLite (`.db`)** files. The database file must reside in the same directory from which the app is started, because the path is relative. If the file is missing, the app shows a "Connection Failed" message that says the file was not found. Other databases need a code change and extra drivers.
* **Fixed settings.** The model name, the temperature, and the database filename are set in the code and cannot be changed from the interface.
* **Deprecated agent interface.** The agent is created with `langgraph.prebuilt.create_react_agent`, which is deprecated in LangGraph 1.0 and newer and announced for removal in 2.0. The pinned versions keep the app working, and they print a deprecation warning in the terminal. Upgrading the libraries later requires moving to `create_agent`.
* **Bring your own API key.** The app depends on the user's own Gemini key and its quota. Table definitions, sample rows, query results, and the chat are sent to Google's API.
* **No streaming of the final answer.** The answer is displayed when the agent finishes.

### 🔬 Model & Domain Limitations
* **Answers are not guaranteed to be correct.** A generated query can run successfully and still answer a slightly different question than the one you meant. Check important results in the reasoning trace.
* **Explanations are interpretations.** When the agent explains why a result happened, that explanation comes from the model's general reasoning and is not stored in the database.
* **Language enforcement is instruction-based.** The language rule is part of the prompt. It guides the model strongly, and it is not a technical filter.
* **Vague questions can be misread.** If a question does not name the right column or value, the agent has to guess which ones are meant.

---

## 🚀 Future Work
* **Live reasoning trace.** Stream the steps to the screen while the agent works, instead of showing the whole trace at the end.
* **Keep traces in the chat history.** Save the trace of each answer so that earlier answers can still be checked.
* **Database selection.** Let users upload a SQLite file or type a connection address in the interface instead of editing the code.
* **Migrate to the current agent interface.** Move from `langgraph.prebuilt.create_react_agent` to `create_agent` in `langchain.agents`, and test the newer library versions.
* **Memory control.** Send only the most recent messages, or a summary of the older ones, to the model, so that long conversations stay fast.
* **Model and language settings.** Let users choose the model and the temperature from the sidebar.
* **Chat export.** Let users download the conversation and the generated queries.

---
**Author:** [Silvio Christian, Joe](https://www.linkedin.com/in/silvio-christian-joe)
*"Transparent Reasoning. Data-Driven Answers."*
