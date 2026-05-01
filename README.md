# AI-Powered Incident RCA Assistant

This project uses Amazon Bedrock and Python to analyze application logs and generate automated Root Cause Analysis (RCA) reports.

## 🚀 Features

- Analyze incident logs
- Generate RCA using AI (Amazon Bedrock - Nova Lite)
- Structured output (summary, timeline, root cause, fixes)
- Fully automated pipeline

## 🧠 Architecture

Logs → Python Script → Amazon Bedrock → RCA Report

## 📁 Project Structure
ai-incident-rca/
sample_data/
prompts/
src/
rca_report.md


## ⚙️ Setup

1. Install dependencies:
```bash
pip3 install boto3
Configure AWS:
aws configure
Run the script:
python3 src/main.py
🧪 Sample Output

See rca_report.md for generated RCA.

📌 Tech Stack
Python
Amazon Bedrock
AWS CLI

---

# 🔧 Step 3: Initialize git

From project root:

```bash
git init
git add .
git commit -m "Initial commit - AI RCA assistant using Amazon Bedrock"
