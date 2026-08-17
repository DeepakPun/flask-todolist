# Flask Persistent CRUD Workspace (V1.5)

A lightweight, local training sandbox designed to refresh core Flask microservice patterns, Jinja2 context orchestration, and Tailwind CSS layouts. This app utilizes a local database stack to persist operational workspace context across system restarts.

---

## 🏗️ Technical Architecture & Features

This project serves as a local code training pattern before transitioning toward container infrastructure (`V2` Docker Compose environments).

*   **Database Management:** Powered by an integrated SQLite file engine (`todo.db`) combined with Flask-SQLAlchemy object mapping.
*   **Full CRUD Engine:** Implements structural Create, Read, Update (via dynamic inline template fields), and Toggle operations.
*   **Security Validation Filters:** Backend constraint pipelines prevent deletion tasks unless row entries match completed boolean validation rules.
*   **Tailwind UI Utility Layer:** Leverages native fluid viewport bounds with strict truncation controls (`min-w-0` grids) to manage long task text.

---

## 📁 System Folder Tree

```text
flask-todolist/
├── .gitignore          # Version control file exclusions
├── app.py              # Application initialization, models, and routes
├── requirements.txt    # Frozen dependency ledger
└── templates/
    └── index.html      # Jinja2 layouts with embedded Tailwind
```

---

## 🚀 Setup and Local Bootstrap

Ensure your local machine has Python 3 installed before walking through these shell instructions.

### 1. Provision the Environment Boundary
Open a shell window directly inside the cloned root project directory and create your virtual environment workspace:

```bash
# Create the environment folder block
python3 -m venv .venv

# Activate the workspace sandbox (macOS / Linux)
source .venv/bin/activate

# Activate the workspace sandbox (Windows Command Prompt)
# .venv\Scripts\activate
```

### 2. Hydrate Project Dependencies
With the active environment indicator `(.venv)` showing on your prompt line, download and map the locked packages:

```bash
pip install -r requirements.txt
```

### 3. Kickstart the Application Server
Run the application execution script directly to automatically evaluate schema creations and spin up local ports:

```bash
python3 app.py
```

Open up your browser workspace page and navigate directly to **`http://127.0.0.1:5001`**.

---

## ⚡ Developer Cheatsheet: Flask to DB Operations

The application maps state triggers to specific SQL transactional tasks:
*   **Read:** Evaluates `Todo.query.all()` to pull down all available records during initial route routing.
*   **Create:** Instantiates a new `Todo(task=...)` blueprint tracking structure and fires `db.session.commit()`.
*   **Update:** Triggers contextual queries parsing `?edit=<id>` request tokens to switch text spans to form inputs inline.
*   **Delete:** Enforces conditional structural tests before dispatching `db.session.delete(row)` mutations.
