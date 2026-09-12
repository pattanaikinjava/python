# Python FastAPI + MongoDB Atlas Notes

## 1. FastAPI

* **FastAPI** is a modern Python web framework for building REST APIs.
* It heavily depends on **Python type hints** (e.g., `int`, `str`, `bool`, `float`) for:

  * Request validation
  * Automatic data conversion
  * Interactive API documentation (Swagger UI)
  * Better editor support and autocomplete

---

# 2. MongoDB Atlas

## Cluster Connection String

```text
mongodb+srv://<db_user>:<db_password>:<db_password>@mongodb-fastapi.67pak0u.mongodb.net/?appName=mongodb-fastapi
```

### Username

```text
<db_user>
```

### Password

```text
<db_password>
```

### Connection String

```text
mongodb+srv://<db_user>:<db_password>@mongodb-fastapi.67pak0u.mongodb.net/
```
### Sample Database 

```text
sample_mflix
```

---

# 3. Python Virtual Environment

A **Virtual Environment (venv)** is an isolated Python environment created for a specific project.

It contains:

* Python Interpreter
* Installed Packages (Libraries)
* Project Dependencies

### Advantages

* Isolates project dependencies
* Prevents package version conflicts
* Keeps the global Python installation clean
* Makes projects easier to share and reproduce

When the virtual environment is activated, the terminal looks like:

```powershell
(.venv) PS C:\Users\LENOVO\Documents\workspaces\python\fast-api-project>
```

---

# 4. Package Installation

## Install FastAPI

```bash
pip install fastapi
```

## Install Uvicorn

```bash
pip install "uvicorn[standard]"
```

## Install FastAPI Standard Package

```bash
pip install "fastapi[standard]"
```

---

# 5. Upgrade pip

```bash
python.exe -m pip install --upgrade pip
```

Example Output:

```text
Installing collected packages: pip

Attempting uninstall: pip
Found existing installation: pip 26.0.1

Uninstalling pip-26.0.1:
Successfully uninstalled pip-26.0.1

Successfully installed pip-26.1.2
```

---

# 6. Running the FastAPI Application

Run the application using Uvicorn:

```bash
uvicorn main:app --reload
```
If not work, use relative path ->   ..\.venv\Scripts\python.exe -m uvicorn main:app --reload

To change port number ->
..\.venv\Scripts\python.exe -m uvicorn main:app --reload --port 8080

Where:

* `main` → `main.py`
* `app` → `app = FastAPI()`
* `--reload` → Automatically reloads the server whenever code changes are detected.

Example Output:

```text
INFO: Will watch for changes in these directories:
['C:\\Users\\LENOVO\\Documents\\workspaces\\python\\fast-api-project']

INFO: Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)

INFO: Started reloader process using WatchFiles

INFO: Started server process

INFO: Waiting for application startup.

INFO: Application startup complete.
```

---

# 7. API URLs

### Home Endpoint

```text
http://127.0.0.1:8000/
```

### Swagger UI (Interactive API Documentation)

```text
http://127.0.0.1:8000/docs
```

### ReDoc Documentation

```text
http://127.0.0.1:8000/redoc
```

---

# 8. Important Notes

* FastAPI automatically validates request data using Python type hints.
* `None` in Python is converted to `null` in JSON responses.
* Always create a **virtual environment** for each Python project.
* Use `uvicorn main:app --reload` during development for automatic server reloading.
* MongoDB Atlas provides a cloud-hosted MongoDB database that can be connected using the MongoDB connection string.


# 9. Install pymongo
& "C:\Users\LENOVO\AppData\Roaming\Python\Scripts\uv.exe" add motor pymongo

# 9. Mongodb Atlas
https://cloud.mongodb.com/v2#/org/6a5b110585cf74c924b107ce/projects