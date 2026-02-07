# 🎧 MoodMatch AI

MoodMatch AI is a simple semantic search application that finds moods similar to how a user feels.

It converts text into embeddings using a transformer model, stores them in the Endee vector database, and retrieves the most similar results based on cosine similarity.

The project also includes a Streamlit web interface for easy interaction.

---

## 🚀 What This Project Does

Example:

User types:
"I feel lonely"

System understands the meaning (not just keywords) and returns similar emotional statements like:

- I feel lonely and miss someone  
- I feel lost in life  
- I feel empty inside  

---

## 🧠 How It Works

1. Sentences are converted into vectors using `sentence-transformers`.
2. These vectors are stored inside Endee.
3. When a user enters a new feeling, it is also converted to a vector.
4. Endee finds the closest vectors using similarity search.
5. Top matches are displayed.

---

## 🧱 Architecture

User Input  
→ Embedding Model  
→ Endee Vector Database  
→ Similarity Search  
→ Display Results  

---

## 🛠 Tech Stack

- Python  
- Sentence Transformers  
- Endee Vector Database  
- Streamlit  

---

---

## ⚙️ Setup Instructions

### 1️⃣ Install dependencies


### 2️⃣ Create index


### 3️⃣ Insert data


### 4️⃣ Run Streamlit app


---

## 💻 Alternative: Run in Terminal


---

## ✨ Example Queries

Try typing:

- I feel lonely  
- I am stressed  
- I am happy  
- I feel nervous  

---

## 🎯 Key Learning Outcomes

This project demonstrates:

- how embeddings work  
- how vector databases store meaning  
- how similarity search is performed  
- how to build an end-to-end AI pipeline  
- how to expose ML systems via UI  

---

## 🚧 Future Improvements

- Add larger dataset  
- Support custom mood insertion  
- Add filtering by categories  
- Deploy online  

---

## 👩‍💻 Author

Shreya P


## 📂 Project Structure

