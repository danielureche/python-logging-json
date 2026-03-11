# 📋 JSON to CSV Report Generator with Logging

A Python exercise that demonstrates how to build a file processing pipeline (JSON → CSV) with professional logging using Python's built-in `logging` module.

---

## 🎯 Objective

- Read user data from a **JSON file** and export it as a **CSV report**.
- Log all processing steps and errors using `logging.basicConfig`.
- Use **per-module loggers** with `getLogger(__name__)`.
- Persist logs to a file in **append mode** so history is never overwritten.

---

## 📁 Project Structure

```
python_logging_json/
├── main.py               # Entry point: logging setup and pipeline orchestration
├── process.py            # Processing module: JSON reader and CSV writer
├── users.json            # Input data file
├── app.log               # Auto-generated log file (created at runtime)
└── users_report.csv      # Auto-generated CSV report (created at runtime)
```

---

## 📄 File Descriptions

### `main.py`
Configures logging globally via `basicConfig` and orchestrates the pipeline by calling `read_json` and `generate_csv` in sequence. Wraps the entire process in a `try/except` block and logs a `CRITICAL` message if anything fails unexpectedly.

### `process.py`
Contains the two core processing functions. Uses a **module-level logger** (`getLogger(__name__)`) so every log message is traceable to this module.

| Function | Description | Log Level |
|---|---|---|
| `read_json(path)` | Reads and parses a JSON file | `INFO` (success), `ERROR` (file not found or bad format) |
| `generate_csv(users, output_path)` | Writes user data to a CSV file | `INFO` (success), `ERROR` (write failure) |

### `users.json`
Input file containing a list of user objects with the fields `id`, `name`, and `role`.

```json
[
  {"id": 1, "name": "Bryan", "role": "DevOps"},
  {"id": 2, "name": "Ana",   "role": "QA"},
  {"id": 3, "name": "Luis",  "role": "Backend"}
]
```

---

## ⚙️ Logging Configuration

Configured once in `main.py` using `basicConfig`:

| Parameter | Value | Description |
|---|---|---|
| `level` | `DEBUG` | Captures all log levels |
| `format` | `%(asctime)s [%(levelname)s] (%(name)s) %(message)s` | Timestamp, level, module, message |
| `datefmt` | `%Y-%m-%d %H:%M:%S` | Human-readable timestamps |
| `filename` | `app.log` | Output log file |
| `filemode` | `a` | Append mode — logs accumulate across runs |

**Example output in `app.log`:**
```
2024-01-15 10:45:00 [INFO]     (process) File 'users.json' uploaded successfully
2024-01-15 10:45:00 [INFO]     (process) CSV generated successfully: 'users_report.csv'
2024-01-15 10:45:00 [INFO]     (__main__) Process completed successfully
```

**Example output when a file is missing:**
```
2024-01-15 10:45:00 [ERROR]    (process) File 'users.json' not found
2024-01-15 10:45:00 [CRITICAL] (__main__) The process failed
```

---

## 🚀 How to Run

```bash
# Navigate to the project directory
cd practice_logging_json

# Run the main script
python main.py
```

After running, two files will be generated automatically:
- **`app.log`** — contains the execution log.
- **`users_report.csv`** — contains the exported user data.

---

## 📚 Key Concepts

- **`logging.basicConfig`** — a quick way to configure the root logger with a single call; applies globally to all modules.
- **`filemode="a"`** — append mode keeps logs from previous runs intact, which is ideal for tracking history across executions.
- **`getLogger(__name__)`** — per-module loggers make it easy to identify the source of each log entry.
- **Exception propagation** — `process.py` logs the error and re-raises it with `raise`, letting `main.py` catch it and log a top-level `CRITICAL` alert.
- **Log levels used:**

| Level | When it's used |
|---|---|
| `DEBUG` | Enabled globally but not explicitly triggered in this exercise |
| `INFO` | Successful file read and CSV generation |
| `ERROR` | File not found, bad JSON format, or CSV write failure |
| `CRITICAL` | Unhandled exception caught in `main()` |
