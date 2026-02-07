from embedder import embed
from endee_client import get_index

# ------------------------------------------------------------------
# Bigger mood dataset = better accuracy
# ------------------------------------------------------------------
texts = [
    "I feel lonely and miss someone",
    "Feeling anxious about my future",
    "I'm very happy and confident today",
    "Overthinking late at night",
    "Feeling calm and peaceful",
    "I want someone to talk to",
    "I feel emotionally drained",
    "I am stressed about exams",
    "I am excited for my trip",
    "I feel ignored by everyone",
    "I feel loved and cared for",
    "I can't sleep at night",
    "I feel heartbroken",
    "I am proud of myself",
    "I feel lost in life",
    "I am motivated to work hard",
    "I need a break from everything",
    "I feel hopeful about tomorrow",
    "I am nervous about results",
    "I feel empty inside"
]

# ------------------------------------------------------------------
# Connect to Endee
# ------------------------------------------------------------------
index = get_index()

# Convert moods → embeddings
vectors = embed(texts)

# Build batch
batch = []
for i, (text, vector) in enumerate(zip(texts, vectors)):
    batch.append({
        "id": f"doc_{i}",
        "vector": vector,
        "metadata": {"text": text}
    })

# Insert
index.upsert(batch)

print("✅ Moods inserted successfully!")
print("Total vectors in DB:", index.count)
