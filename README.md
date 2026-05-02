# 📄 Offline Document AI (RAG System)

An **offline AI-powered document question-answering system** built using **Retrieval-Augmented Generation (RAG)** and **Clean Architecture**.

Upload a PDF, ask questions, and get accurate answers — **without any external APIs or cost**.

---

## 🚀 Features

* 📄 Upload PDF documents
* 🔍 Ask natural language questions
* ⚡ Semantic search using vector embeddings
* 🧠 AI-powered answer extraction
* 📴 Fully offline (no OpenAI / paid APIs)
* 🏗 Clean Architecture (scalable & maintainable)
* 💻 Interactive UI with Gradio

---

## 🧠 How It Works

```text
PDF → Text Extraction → Chunking → Embeddings → FAISS Search → QA Model → Answer
```

### Pipeline Steps

1. Extract text from PDF
2. Split text into chunks
3. Generate embeddings for each chunk
4. Store embeddings in FAISS vector database
5. Retrieve most relevant chunks
6. Use QA model to extract answer

---

## 🏗 Clean Architecture

This project follows **Clean Architecture principles**, ensuring separation of concerns and maintainability.

```text
Presentation Layer (Gradio UI)
        ↓
Application Layer (Use Cases)
        ↓
Domain Layer (Entities & Interfaces)
        ↓
Infrastructure Layer (External Services)
```

### 📌 Layer Breakdown

#### 1. Presentation Layer

* Handles user interaction (Gradio UI)
* File: `main.py`

#### 2. Application Layer (Use Cases)

* Contains business logic
* Orchestrates flow between components
* Examples:

  * `process_pdf.py`
  * `ask_question.py`

#### 3. Domain Layer

* Core system definitions
* Includes:

  * Entities
  * Interfaces (contracts)
* Independent of frameworks and libraries

#### 4. Infrastructure Layer

* Implements external dependencies:

  * PDF parsing (PyMuPDF)
  * Embeddings (Sentence Transformers)
  * Vector search (FAISS)
  * QA model (Hugging Face)

---

### 🔄 Dependency Rule

Dependencies always point **inward**:

```text
UI → Application → Domain ← Infrastructure
```

* Domain does not depend on anything
* Application depends only on Domain
* Infrastructure depends on Domain
* UI depends on Application

---

## 🛠 Tech Stack

* Python 3.11
* PyMuPDF (PDF processing)
* Sentence Transformers (embeddings)
* FAISS (vector search)
* Hugging Face Transformers (QA model)
* Gradio (UI)

---

## 📁 Project Structure

```text
doc-ai-rag/
│
├── applications/        # Use cases (business logic)
├── domain/              # Entities & interfaces
├── infrastructure/      # External implementations
├── utils/               # Helper utilities
├── main.py              # Entry point (Gradio UI)
├── requirements.txt
```

---

## ▶️ Run Locally

### 1. Clone repository

```bash
git clone https://github.com/jigar541patel/doc-ai-rag.git
cd doc-ai-rag
```

### 2. Create virtual environment

```bash
python3.11 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run application

```bash
python main.py
```

### 5. Open in browser

```text
http://127.0.0.1:7860
```

---

## 🧪 Example Questions

* What is the total amount?
* Who is the customer?
* What items are listed?
* What is the invoice number?

---

## ⚠️ Limitations

* Works best with **text-based PDFs**
* Does not support scanned/image PDFs (OCR planned)
* Limited summarization capability (extractive QA only)

---

## 🚀 Future Improvements

* 🔥 Add LLM integration (llama.cpp / Mistral)
* 🧾 Add OCR for scanned PDFs
* 📊 Improve retrieval accuracy
* ✨ Add PDF answer highlighting
* 🌐 Deploy live demo

---

## 🎯 Key Learnings

* Retrieval-Augmented Generation (RAG)
* Vector similarity search (FAISS)
* Embedding-based retrieval
* Clean Architecture design
* Offline AI system development

---

## 📸 Demo

> Add screenshot here
> Example:
> `![Demo](assets/demo.png)`

---

## 👨‍💻 Author

**Jigar Patel**

---

## ⭐ Support

If you found this useful, consider giving it a ⭐ on GitHub!
