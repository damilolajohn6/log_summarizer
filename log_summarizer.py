import json
import sys
from collections import Counter

def anonymize_email(email: str):
    if "@" not in email:
        return email
    name, domain = email.split("@", 1)
    return f"{name[:3]}***@{domain}"

def summarize_logs(file_path: str):
    total_reg = total_login_success = total_login_fail = 0
    fail_counts = Counter()

    try:
        with open(file_path, "r") as f:
            for line in f:
                try:
                    log = json.loads(line)
                except json.JSONDecodeError:
                    continue

                event = log.get("event")
                email = log.get("email", "")
                if event == "register":
                    total_reg += 1
                elif event == "login_success":
                    total_login_success += 1
                elif event == "login_failure":
                    total_login_fail += 1
                    fail_counts[email] += 1
    except FileNotFoundError:
        print(f"❌ File not found: {file_path}")
        return

    print(f"Total registrations: {total_reg}")
    print(f"Total login successes: {total_login_success}")
    print(f"Total login failures: {total_login_fail}\n")

    if fail_counts:
        print("Top 5 emails with most login failures:")
        for email, count in fail_counts.most_common(5):
            print(f"  {anonymize_email(email)} — {count} failures")
    else:
        print("No login failures found.")


if __name__ == "__main__":
    # Default to logs.jsonl if not specified
    file_path = sys.argv[1] if len(sys.argv) > 1 else "logs.jsonl"
    summarize_logs(file_path)
