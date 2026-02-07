from sentence_transformers import SentenceTransformer

# Load model once
model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

def embed(texts):
    """
    Convert text or list of texts into embeddings.
    """
    if isinstance(texts, str):
        texts = [texts]

    return model.encode(texts).tolist()
