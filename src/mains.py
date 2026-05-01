from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

LOG_FILE = BASE_DIR / "sample_data" / "incident_001_logs.txt"
PROMPT_FILE = BASE_DIR / "prompts" / "rca_prompt.txt"
OUTPUT_FILE = BASE_DIR / "rca_report.md"


def read_file(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        return file.read()


def write_file(file_path, content):
    with open(file_path, "w", encoding="utf-8") as file:
        file.write(content)


def generate_mock_rca(logs):
    return f"""
# Incident RCA Report

## 1. Incident Summary
The payment-service experienced increased latency and HTTP 500 errors shortly after deployment.

## 2. Timeline
- 10:01:12 - Deployment started
- 10:04:35 - Deployment completed
- 10:06:10 - Increased latency detected
- 10:07:22 - DB timeout started
- 10:09:44 - Connection pool exhausted
- 10:15:30 - Rollback started
- 10:20:10 - System stabilized

## 3. Probable Root Cause
Database connection pool exhaustion after deployment.

## 4. Evidence

```text
{logs}
5. Immediate Fix

Rollback and monitor DB connections.

6. Long-term Prevention
Add connection pool monitoring
Add auto rollback
Load testing before release
"""

def main():
	logs = read_file(LOG_FILE)
	prompt_template = read_file(PROMPT_FILE)

final_prompt = prompt_template.replace("{logs}", logs)

print("Prompt prepared successfully.")
print("Generating mock RCA report...")

rca_report = generate_mock_rca(logs)

write_file(OUTPUT_FILE, rca_report)

print(f"RCA report created: {OUTPUT_FILE}")

if name == "main":
main()
