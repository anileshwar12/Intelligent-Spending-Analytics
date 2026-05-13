import httpx
import json

OLLAMA_URL = "http://localhost:11434/api/generate"

async def extract_with_llm(ocr_markdown: str):
    # Notice the added {" at the end of the prompt to force JSON start
    prompt = f"""### Instruction:
Extract the Merchant, Date, and Total from the OCR text.

### OCR Text:
{ocr_markdown}

### Response (JSON):
{{" """

    async with httpx.AsyncClient(timeout=60.0) as client: # Increased timeout for local CPU
        try:
            response = await client.post(OLLAMA_URL, json={
                "model": "receipt-ai",
                "prompt": prompt,
                "stream": False,
                "format": "json"
            })
            
            if response.status_code == 200:
                raw_response = response.json()["response"]
                
                if not raw_response.strip().startswith("{"):
                    raw_response = "{" + raw_response
                
                return json.loads(raw_response)
        except Exception as e:
            print(f"LLM Error: {e}")
            
        return {"merchant": None, "date": None, "total": None}