from pathlib import Path
import boto3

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


def generate_ai_rca(prompt):
    client = boto3.client("bedrock-runtime", region_name="us-east-1")

    response = client.converse(
        modelId="amazon.nova-lite-v1:0",
        messages=[
            {
                "role": "user",
                "content": [
                    {"text": prompt}
                ]
            }
        ],
        inferenceConfig={
            "maxTokens": 1200,
            "temperature": 0.3
        }
    )

    return response["output"]["message"]["content"][0]["text"]


def main():
    logs = read_file(LOG_FILE)
    prompt_template = read_file(PROMPT_FILE)

    final_prompt = prompt_template.replace("{logs}", logs)

    print("Prompt prepared successfully.")
    print("Generating AI RCA report using Nova Lite...")

    rca_report = generate_ai_rca(final_prompt)

    write_file(OUTPUT_FILE, rca_report)

    print(f"AI RCA report created: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
