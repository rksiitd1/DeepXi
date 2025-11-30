# 🛰️ DeepXi — System & Storage Explorer

A fast, read-only, Python-based toolkit to **understand**, **analyze**, and **visualize** disk usage.
Designed for developers, students, and anyone whose laptop is “mysteriously full”.

DeepXi gives you **clear insights**, **visual breakdowns**, and **smart suggestions** to manage disk space safely.

---

## 🚀 Features

* 📊 Treemap visualizations of folder sizes
* 📦 File-extension statistics (CSV + charts)
* 🗃️ Top N largest files
* 🔍 Duplicate file detection (xxhash-based, fast)
* 🕒 Recently modified large files
* 🧠 Smart archive suggestions
* 🔧 Simple command-line interface:

```
deepxi <command> [args]
```

All scripts are **read-only** — DeepXi never deletes or alters files.

---

## 📥 Installation

### 1) Clone the repository

```bash
git clone https://github.com/<your-username>/DeepXi.git
cd DeepXi
```

### 2) Create & activate virtual environment

**Windows (PowerShell):**

```powershell
python -m venv .venv
Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3) Install dependencies

```bash
pip install -r requirements.txt
pip install -e .
```

Now the `deepxi` command is available globally.

---

## 🧪 Quick Start

### Generate a report for any folder

```bash
deepxi disk-report C:/Users/You --top 20 --out report
```

Output folder contains:

```
report/
  treemap.png
  extensions.png
  disk_folders.csv
```

---

## 🔨 Commands Reference

### **disk-report** — Treemap + extension statistics

```bash
deepxi disk-report <path> --top 20 --out myreport
```

### **large-files** — Largest individual files

```bash
deepxi large-files <path> --top 50 --min-size 10M
```

### **dupes** — Find duplicate files

```bash
deepxi dupes <path> --min-size 1M --out duplicates.csv
```

### **ext-stats** — Breakdown by file extension

```bash
deepxi ext-stats <path> --out ext_stats.csv
```

### **recent-large** — Recently modified large files

```bash
deepxi recent-large <path> --days 30 --min-size 50M
```

### **suggest-archive** — Folders recommended for archiving

```bash
deepxi suggest-archive <path> --age-days 180 --top 25
```

---

## 📁 Project Structure

```
DeepXi/
├── deepxi/
│   ├── cli.py
│   ├── __init__.py
│   └── commands/
│       ├── disk_report.py
│       ├── ext_stats.py
│       ├── find_duplicates.py
│       ├── large_files.py
│       ├── recent_large.py
│       └── suggest_archive.py
├── requirements.txt
├── pyproject.toml
├── setup.py
└── README.md
```

---

## 🤝 Contributing

Contributions are welcome! You can:

* Add new analysis modules in `deepxi/commands/`
* Improve visuals or statistical outputs
* Optimize performance for large drives
* Add interactive dashboards

Workflow:

```bash
git checkout -b feature-name
# make your changes
git commit -am "Add feature: ..."
git push origin feature-name
```

Then open a Pull Request.

---

## 🗺️ Roadmap

* [ ] Interactive Plotly dashboards
* [ ] Cross-drive comparisons
* [ ] SSH remote folder support
* [ ] PDF export
* [ ] Publish on PyPI
* [ ] GitHub Actions CI

---

## 💡 License

MIT License. You are free to use, modify, and distribute DeepXi.

---

Made with ❤️ by **Ratnesh Kumar Sharma**
