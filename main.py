from embedder import embed
from endee_client import search_vectors

# -------------------------------------------------
# SAME DATA you used while inserting
# -------------------------------------------------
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

# id → text mapping
id_to_text = {f"doc_{i}": text for i, text in enumerate(texts)}


def main():
    print("\n🎧 MoodMatch AI is ready!")
    print("Type how you feel (or 'exit' to quit)\n")

    while True:
        query = input("👉 Your mood: ")

        if query.lower() == "exit":
            print("Goodbye 👋")
            break

        query_vector = embed(query)[0]
        results = search_vectors(query_vector, top_k=3)

        print("\n✨ Top Matches:\n")

        for i, r in enumerate(results, 1):
            doc_id = r.get("id")
            text = id_to_text.get(doc_id, "Unknown text")
            score = r.get("similarity")

            print(f"{i}. {text}  (score: {round(score, 3)})")

        print("\n" + "-" * 40 + "\n")


if __name__ == "__main__":
    main()
