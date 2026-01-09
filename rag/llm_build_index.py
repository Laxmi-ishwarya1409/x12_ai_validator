import json
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer
from google import genai
from dotenv import load_dotenv
import os

# ================= CONFIG =================
load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")

MODEL = "models/gemini-pro-latest"
INDEX_PATH = "x12_rules.index"
META_PATH = "x12_rules.npy"
OUTPUT_FILE = "output_llm.txt"

client = genai.Client(api_key=API_KEY)

# ================= LOAD MEMORY =================
embed_model = SentenceTransformer("all-MiniLM-L6-v2")
faiss_index = faiss.read_index(INDEX_PATH)
knowledge = np.load(META_PATH, allow_pickle=True)

# ================= FILE READER =================
def read_file(path):
    with open(path, encoding="utf-8") as f:
        return f.read()

# ================= RAG =================
def retrieve_context(query, k=4):
    vec = embed_model.encode([query])
    _, idx = faiss_index.search(np.array(vec), k)
    return "\n".join(knowledge[i] for i in idx[0])

# ================= PROMPT BUILDER =================
def build_prompt(prod, test):
    rules = retrieve_context("X12 validation rules PO1 BEG ISA GS ST SE GE IEA")

    return f"""
You are an enterprise X12 EDI validator.

Rules:
{rules}

Task:
Compare PROD and TEST X12 documents.
Return only valid JSON in this format:

{{
  "summary": {{
    "structural_errors": 0,
    "business_errors": 0,
    "business_differences": 0
  }},
  "differences": [
    {{
      "segment": "",
      "type": "",
      "category": "",
      "prod": "",
      "test": ""
    }}
  ]
}}

PROD:
{prod}

TEST:
{test}
"""

# ================= LLM =================
def validate_with_llm(prod, test):
    prompt = build_prompt(prod, test)

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt
    )

    return json.loads(response.text)

# ================= REPORT =================
def write_report(data):
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write("LLM X12 VALIDATION REPORT\n")
        f.write("=" * 60 + "\n\n")

        s = data["summary"]
        f.write(f"Structural Errors   : {s['structural_errors']}\n")
        f.write(f"Business Errors     : {s['business_errors']}\n")
        f.write(f"Business Differences: {s['business_differences']}\n\n")

        f.write("DETAILS\n")
        for d in data["differences"]:
            f.write("-" * 60 + "\n")
            f.write(f"Segment   : {d['segment']}\n")
            f.write(f"Type      : {d['type']}\n")
            f.write(f"Category  : {d['category']}\n")
            f.write(f"PROD      : {d['prod']}\n")
            f.write(f"TEST      : {d['test']}\n")

# ================= MAIN =================
def main():
    prod = read_file("sample_data/prod.x12")
    test = read_file("sample_data/test.x12")

    result = validate_with_llm(prod, test)
    write_report(result)

    print("✅ Validation complete. See output_llm.txt")

main()
