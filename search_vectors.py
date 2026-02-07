from embedder import embed
from endee_client import get_index

# ------------------------------------------------------------------
# Mood lookup table (maps vector IDs → original text)
# ------------------------------------------------------------------
MOOD_LOOKUP = {
    "doc_0": "I feel lonely and miss someone",
    "doc_1": "Feeling anxious about my future",
    "doc_2": "I'm very happy and confident today",
    "doc_3": "Overthinking late at night",
    "doc_4": "Feeling calm and peaceful"
}

# ------------------------------------------------------------------
# Connect to Endee index
# ------------------------------------------------------------------
index = get_index()

# ------------------------------------------------------------------
# New mood from a user
# ------------------------------------------------------------------
new_mood = "I feel lonely and can't stop overthinking"

# Convert mood → embedding
query_vector = embed(new_mood)[0]

# ------------------------------------------------------------------
# Search similar moods
# ------------------------------------------------------------------
results = index.query(query_vector, top_k=3)

# ------------------------------------------------------------------
# Print nicely
# ------------------------------------------------------------------
print("\n🧠 User mood:")
print(new_mood)

print("\n💞 Top Mood Matches:")
for match in results:
    mood_text = MOOD_LOOKUP.get(match["id"], "Unknown mood")
    similarity = match.get("similarity", 0)
    print("-", mood_text, "| similarity:", round(similarity, 3))
