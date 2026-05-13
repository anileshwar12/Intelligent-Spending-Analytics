from sentence_transformers import SentenceTransformer, util
import torch

embedder = SentenceTransformer('all-MiniLM-L6-v2')

CATEGORIES = ["Food & Beverage", "Groceries", "Transport & Fuel", "Electronics", "Health", "Shopping"]
CATEGORY_EMBEDDINGS = embedder.encode(CATEGORIES, convert_to_tensor=True)

def predict_category_semantic(merchant: str, ocr_text: str):

    query = f"{merchant} {ocr_text[:200]}"
    query_embedding = embedder.encode(query, convert_to_tensor=True)
    
    cos_scores = util.cos_sim(query_embedding, CATEGORY_EMBEDDINGS)[0]
    top_results = torch.topk(cos_scores, k=1)
    
    index = top_results[1].item()
    score = top_results[0].item()
    
    return {
        "category": CATEGORIES[index],
        "confidence": round(score, 4)
    }