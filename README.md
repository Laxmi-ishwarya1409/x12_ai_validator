# 🧠 X12 AI Validator  
### LLM + RAG Based Enterprise EDI Validation System

---

## 📌 Overview

This project is an AI-powered X12 EDI validation engine that replaces traditional rule engines with **LLM-based reasoning** and **prompt engineering**.

It combines:
- Prompt Engineering  
- Vector Database (FAISS)  
- RAG (Retrieval Augmented Generation)  
- Gemini LLM  
- Enterprise-grade validation output  

---

## 🧩 High-Level Processing Flow

```
Read PROD & TEST EDI
        ↓
Build Smart Prompt (inject business rules)
        ↓
Call Gemini LLM
        ↓
Parse LLM JSON Response
        ↓
Write output_llm.txt report
```

---

## 🧬 Architecture

```
v1.txt (Business Rules & Prompts)
        ↓
build_index.py → FAISS (x12_rules.index, x12_rules.npy)
        ↓
x12_llm_validator.py
        ↓
Gemini LLM (Reasoning)
        ↓
output_llm.txt (Validation Report)
```

---

## 🧭 System Flow Diagram

```mermaid
flowchart TD

A[v1.txt\nBusiness Rules & Prompt Engineering]
B[build_index.py\nVector Builder]
C[(FAISS Vector Store\nx12_rules.index + x12_rules.npy)]
D[x12_llm_validator.py\nAI Validation Engine]
E[Gemini LLM\nReasoning Engine]
F[output_llm.txt\nFinal Report]

A --> B
B --> C
C --> D

G[PROD X12 File]
H[TEST X12 File]

G --> D
H --> D

D -->|Build Smart Prompt\n(Rules + PROD + TEST)| E
E -->|Structured JSON Result| D
D --> F
```

---

## 🧠 Core Features

- Structural vs Business error classification  
- PO1 business logic validation  
- Intelligent swap tolerance  
- Noise suppression using AI reasoning  
- Prompt-driven business logic  
- Fully configurable through natural language rules  

---

## 🗂 Project Structure

```
x12-compare/
│
├── v1.txt
├── build_index.py
├── x12_llm_validator.py
├── sample_data/
│   ├── prod.x12
│   └── test.x12
├── x12_rules.index
├── x12_rules.npy
└── output_llm.txt
```

---

## 🚀 How It Works

1. Business rules are written in `v1.txt`  
2. `build_index.py` converts them into AI memory (FAISS)  
3. `x12_llm_validator.py`:
   - Reads PROD and TEST EDI  
   - Retrieves relevant knowledge from FAISS  
   - Builds structured LLM prompt  
   - Sends to Gemini LLM  
   - Parses JSON response  
   - Writes professional validation report  

---

## 🧪 Setup & Run

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Set API key

Create `.env` file:

```env
GEMINI_API_KEY=your_key_here
```

### 3. Build AI memory

```bash
python llm_build_index.py
```

### 4. Run validation

```bash
python x12_llm_validator.py
```

Final output will be in:

```
output_llm.txt
```

---

## 🧠 Why This Is Powerful

This system demonstrates how modern enterprises replace static rule engines with **LLM-driven reasoning systems** using:

- Prompt engineering  
- Vector memory  
- RAG pipelines  
- AI-based decision engines  

---
