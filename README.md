# 🎧 MoodMatch AI  
**Semantic Mood Search using Endee Vector Database**

---

## 📌 Project Overview

MoodMatch AI is an end-to-end semantic search system that understands how a user feels and retrieves emotionally similar statements.

Instead of matching keywords, the system captures the *meaning* of the sentence using embeddings.  
These embeddings are stored and searched efficiently using the Endee vector database.

The project demonstrates how modern AI applications combine language models with vector search infrastructure to build intelligent retrieval systems.

---

## ❓ Problem Statement

Human emotions are complex and often expressed in many different ways.

For example:

"I feel lonely"  
"I feel empty inside"  
"I miss someone badly"

Traditional keyword search may fail because the exact words are different.

The challenge is to **understand similarity in meaning**, not similarity in words.

MoodMatch AI solves this using embedding-based semantic search.

---

## 🧠 System Design / Technical Approach

The system follows a retrieval pipeline:

User Input  
→ Convert to embedding  
→ Search similar embeddings in Endee  
→ Retrieve top matches  
→ Display results

### Step-by-step process

1. A transformer model converts sentences into dense vectors.
2. These vectors are stored in Endee.
3. When a new query is entered, it is also converted into a vector.
4. Endee performs cosine similarity search.
5. The most similar results are returned to the user.

---

## 🗄️ How Endee is Used

Endee acts as the **core vector storage and retrieval engine**.

It is responsible for:

- Storing embeddings  
- Managing the vector index  
- Performing fast nearest-neighbor search  
- Returning ranked matches  

### Operations used in this project

- `create_index` → define vector space  
- `upsert` → insert mood embeddings  
- `query` → retrieve top-k similar vectors  

Without Endee, efficient similarity search at scale would not be possible.

---

## 🖥️ Features

- Semantic understanding of user emotions  
- Top-k similarity retrieval  
- Streamlit web interface  
- CLI alternative  
- Clean modular design  

---

## 🛠 Tech Stack

- Python  
- Sentence Transformers  
- Endee Vector Database  
- Streamlit  

---
## 📂 Project Structure
moodmatch/
│
├── app.py # Streamlit user interface
├── main.py # Terminal interface
├── embedder.py # Embedding generation
├── endee_client.py # Communication with Endee
├── create_index.py # Create vector index
├── insert_moods.py # Insert dataset
├── requirements.txt
└── README.md


---

## ⚙️ Setup & Execution Instructions

### 1️⃣ Install dependencies

pip install -r requirements.txt

---

### 2️⃣ Create the index

python create_index.py

---

### 3️⃣ Insert mood dataset

python insert_moods.py

---

### 4️⃣ Run the Streamlit application

streamlit run app.py

---

## 💻 Run in Terminal (Optional)

python main.py

---

## ✨ Example

Input:I feel lonely

Output:
- I feel lonely and miss someone  
- I feel lost in life  
- I feel empty inside  

---

## 🎯 What This Project Demonstrates

- Understanding of embeddings  
- Vector database integration  
- Similarity search  
- Retrieval pipelines  
- Building AI applications end-to-end  

---

## 🚧 Future Enhancements

- Larger and dynamic datasets  
- User mood submission  
- Filtering & categories  
- Online deployment  

---

## 👩‍💻 Author

Shreya P





