# Intelligent Spending Analytics
### *Hybrid AI Receipt Extraction & Expense Categorization*

A modern, high-performance API pipeline that transforms unstructured receipt images into structured, categorized financial data. This project replaces traditional, fragile regex-based parsing with a robust **Fine-tuned Llama-3** and **Layout-Aware OCR** (Docling) architecture.

---

## 🛠 Tech Stack

| Component | Technology | Role |
| :--- | :--- | :--- |
| **Backend** | Python / FastAPI | High-performance asynchronous API |
| **OCR Engine** | IBM Docling | Layout-aware document-to-markdown conversion |
| **LLM** | Llama-3-8B (Fine-tuned) | Structured entity extraction (Merchant, Date, Total) |
| **Local Inference** | Ollama / GGUF | 4-bit quantized (Q4_K_M) edge inference |
| **Categorization** | Sentence-Transformers | Semantic Vector search for category mapping |
| **Automation** | Infrastructure as Code | Automated setup script for environment & models |

---

## Models Used

1.  **Llama-3-8B-Receipt-Extractor (GGUF):**
    * **Base Model:** Meta-Llama-3-8B
    * **Fine-tuning:** Trained on the **SROIE** dataset using **Unsloth** and **QLoRA** for 300 steps (Loss: ~0.55).
    * **Specialization:** Optimized to handle noisy OCR text and identify the correct "Net Payable" among multiple financial figures.
2.  **all-MiniLM-L6-v2:**
    * A lightweight embedding model used for **Semantic RAG**.
    * It maps extracted merchant names to financial categories (e.g., *Food, Groceries, Travel*) by calculating cosine similarity between vector embeddings.

---

## Getting Started

### Prerequisites
* **Python 3.11**
* **Ollama:** [Download & Install](https://ollama.com/) (Must be running in the background).

### Setup & Installation

1.  **Clone the Repository:**
    ```bash
    git clone [https://github.com/your-username/Intelligent-Spending-Analytics.git](https://github.com/your-username/Intelligent-Spending-Analytics.git)
    cd Intelligent-Spending-Analytics
    ```

2.  **Run the Automation Script:**
    The setup script is located in the `/backend` directory.
    ```bash
    python backend/setup_project.py
    ```

3.  **Verify Ollama Registration:**
    ```bash
    ollama ls
    # Expected output: receipt-ai
    ```

---

## API Documentation

### Extract & Categorize Receipt
**Endpoint:** `POST /receipts/upload`  
**Payload:** `multipart/form-data` (Image file)

**Successful Response Sample:**
```json
{
  "merchant": "LOUIS VUITTON",
  "date": "2026-05-17",
  "total": 545.00,
  "category": "Shopping",
  "confidence": 0.9421,
  "items": [],
  "raw_lines": [
    "## LOUIS VUITTON\nDate: 17/9/18\nTotal: 545.00"
  ]
}
