# TaskTact – Windows-compatible edition

Console-based intelligent task manager using Python, built-in SQLite and Rich.

## Features
- Add, view, update, delete and complete tasks
- Persistent local SQLite database
- Priority, deadline, difficulty, effort and energy tracking
- Explainable rule-based recommendation score
- Deadline Rescue, workload analysis and productivity dashboard

## Run on Windows
1. Extract this ZIP.
2. Open the extracted `TaskTact_Windows_Compatible` folder in VS Code.
3. Open Terminal > New Terminal.
4. Run each command separately:

```powershell
python -m venv .venv
python -m pip install -r requirements.txt
python main.py
```

If `.venv` already exists, skip the first command. SQLite is included with Python; the database file is created automatically.

The recommendation engine is a transparent rule-based system, not a trained machine-learning model.
