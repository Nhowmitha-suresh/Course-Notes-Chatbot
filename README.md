# 💬 Course Notes Chatbot (AI + ML)

### Developed by **Nhowmitha Suresh**  
🎓 Roll No: **23AIA63** | Department: **Artificial Intelligence & Data Science**

---

## 🧠 Overview

This project implements an **AI-powered chatbot** that answers questions directly from your **Artificial Intelligence (AI)** and **Machine Learning (ML)** course notes.  
It uses a **Retrieval-Augmented Generation (RAG)** approach combining document retrieval and language understanding.

The chatbot supports multiple file formats such as `.txt`, `.pdf`, `.docx`, and `.xlsx`, processes them into embeddings, and answers contextually relevant questions.

---

## 🏗️ System Architecture

1. **Document Loading** – Loads your course notes from the `course_notes/` folder.  
2. **Vector Embeddings** – Converts notes into semantic embeddings using HuggingFace models.  
3. **Indexing** – Uses FAISS for fast vector similarity search.  
4. **Retrieval** – Finds the most relevant content chunks for each question.  
5. **Answer Generation** – Combines retrieved content to form contextual answers.

---

## ⚙️ Technologies Used

| Component | Technology |
|------------|-------------|
| Frontend UI | Streamlit |
| Backend Processing | Python |
| Retrieval Engine | LlamaIndex |
| Vector Search | FAISS |
| Embeddings | Hugging Face Transformers |
| Data | Course Notes (AI + ML) |

---

## 🧩 Folder Structure

