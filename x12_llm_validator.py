from dotenv import load_dotenv
import os
from google import genai
import json

# ======================================
# ENV & CLIENT
# ======================================
load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# ======================================
# PROMPT BUILDER (VERSIONED)
# ======================================
def build_prompt(prod_text, test_text):
    with open("llm_prompts/v1.txt", encoding="utf-8") as f:
        template = f.read()

    return template.format(prod=prod_text, test=test_text)

# ======================================
# LLM CALL + RELIABILITY + SAFE JSON PARSER
# ======================================
def validate_with_llm(prod_text, test_text):
    prompt = build_prompt(prod_text, test_text)

    for attempt in range(2):  # retry once
        try:
            response = client.models.generate_content(
                model="models/gemini-2.5-flash",
                contents=prompt,
                config={"temperature": 0.0}
            )

            raw = response.text.strip()

            start = raw.find("{")
            end = raw.rfind("}") + 1

            if start == -1 or end == -1:
                raise ValueError("Invalid JSON returned")

            return json.loads(raw[start:end])

        except Exception as e:
            print(f"Attempt {attempt + 1} failed: {e}")

    raise RuntimeError("LLM validation failed after retries")

# ======================================
# REPORT WRITER
# ======================================
def write_report(result, output_file="output_llm.txt"):
    with open(output_file, "w", encoding="utf-8") as f:
        f.write("LLM X12 VALIDATION REPORT\n")
        f.write("=" * 60 + "\n\n")

        s = result["summary"]
        f.write("SUMMARY\n")
        f.write(f"Structural Errors   : {s['structural_errors']}\n")
        f.write(f"Business Errors     : {s['business_errors']}\n")
        f.write(f"Business Differences: {s['business_differences']}\n\n")

        f.write("DETAILS\n")
        for d in result["differences"]:
            f.write("-" * 60 + "\n")
            f.write(f"Segment   : {d['segment']}\n")
            f.write(f"Type      : {d['type']}\n")
            f.write(f"Category  : {d['category']}\n")
            f.write(f"PROD      : {d['prod']}\n")
            f.write(f"TEST      : {d['test']}\n")

# ======================================
# MAIN
# ======================================
def main():
    with open("sample_data/prod.x12") as f:
        prod = f.read()

    with open("sample_data/test.x12") as f:
        test = f.read()

    result = validate_with_llm(prod, test)
    write_report(result)

    print("✅ LLM Validation complete. Report saved to output_llm.txt")

if __name__ == "__main__":
    main()
