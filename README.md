# Python Dev Tools 🛠️

Collection of standalone Python scripts for common development tasks.

## Tools

### 🧹 `clean_pycache.py`
Recursively removes all `__pycache__` directories from a project.
```bash
python clean_pycache.py
```

---

### 🗺️ `print_routes.py`
Prints all Flask routes in your application (requires Flask app context).
```bash
python print_routes.py
```

---

### 🔍 `find_word.py`
Search for specific strings across your entire codebase.
```bash
# Edit the script to set:
# - objetivo = "your_search_term"
# - raiz = "your/project/path"
python find_word.py
```

---

### 📂 `structure_to_txt.py`
Generates a text file with your project's directory structure.
```bash
python structure_to_txt.py
# Output: structure.txt
```

---

### 📋 `list_python_files.py`
Lists all Python files in a project (excludes venv, __pycache__, etc).
```bash
python list_python_files.py
# Output: all_python_files.txt
```

---

### ⚠️ `check_inline_risk.py`
Scans HTML templates for inline JavaScript/CSS security risks.
```bash
python check_inline_risk.py
```

---

## Usage

Each script is **standalone** and requires minimal dependencies:
- `print_routes.py` requires Flask
- All others are Python stdlib only

Clone and run directly:
```bash
git clone https://github.com/Chavsi/python-dev-tools.git
cd python-dev-tools
python .py
```

---

## Why These Tools?

Built while developing large Flask applications. Needed quick automation for:
- Cleaning build artifacts
- Auditing route structures
- Finding deprecated code patterns
- Documenting project architecture
- Security scanning templates

Simple, effective, no bloat.