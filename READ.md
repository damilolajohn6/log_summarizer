
# 📊 Log Summarizer

A lightweight Python CLI tool that reads CloudWatch-style JSON logs and prints a concise summary of user events (registrations and logins).

---

## 🧩 Features
- 📈 Counts total registrations, login successes, and login failures
- 🔝 Lists top 5 emails with most failed logins
- 🕵️‍♂️ Automatically anonymizes email addresses (e.g., `bob@example.com` → `bob***@example.com`)
- 🧾 Works with `.jsonl` (JSON Lines) logs
- ⚡ Fast and dependency-free

---

## 🧰 Input Format

Each line of `logs.jsonl` should contain one JSON object, for example:
```json
{"event": "register", "email": "alice@example.com"}
{"event": "login_success", "email": "alice@example.com"}
{"event": "login_failure", "email": "bob@example.com"}
{"event": "login_failure", "email": "bob@example.com"}
{"event": "login_failure", "email": "carol@example.com"}
````

---

## ▶️ Usage

### 1️⃣ Run the summarizer

```bash
python log_summarizer.py
```

If no file is provided, the script will automatically look for a file named **`logs.jsonl`** in the current directory.

You can also specify a different log file:

```bash
python log_summarizer.py custom_logs.jsonl
```

---

### 2️⃣ Example Output

```
Total registrations: 1
Total login successes: 1
Total login failures: 3

Top 5 emails with most login failures:
  bob***@example.com — 2 failures
  car***@example.com — 1 failures
```

---

## 🧪 Testing

You can use the included `logs.jsonl` sample file to test the script.

```bash
python log_summarizer.py
```
