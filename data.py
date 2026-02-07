VECTOR_STORE = []

def add_vector(vector_id, vector, metadata):
    VECTOR_STORE.append({
        "id": vector_id,
        "vector": vector,
        "metadata": metadata
    })
