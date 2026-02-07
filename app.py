import streamlit as st
from embedder import embed
from endee_client import search_vectors

# Same texts used while inserting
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

# mapping id → text
id_to_text = {f"doc_{i}": text for i, text in enumerate(texts)}

# ---------------------------------------------------
# UI
# ---------------------------------------------------
st.title("🎧 MoodMatch AI")
st.write("Find moods similar to how you feel using semantic search.")

query = st.text_input("How are you feeling today?")

if st.button("Search") and query:
    query_vector = embed(query)[0]
    results = search_vectors(query_vector, top_k=3)

    st.subheader("Top Matches")

    for i, r in enumerate(results, 1):
        doc_id = r.get("id")
        text = id_to_text.get(doc_id, "Unknown text")
        score = r.get("similarity")
        st.write(f"{i}. {text}  (score: {round(score, 3)})")
