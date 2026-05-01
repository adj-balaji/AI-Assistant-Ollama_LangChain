# 🤖 AI Assistant using Ollama & LangChain

## 🚀 Overview

This project implements a **restricted AI assistant** using:

* 🧠 Local LLM (Ollama – LLaMA 3)
* 🔗 LangChain for prompt orchestration
* 🛡️ Guardrails for safe and controlled responses

Unlike general AI chatbots, this assistant is **domain-restricted** and only responds to:

* Math problems
* Unit conversions
* Data Science topics

---

## 🎯 Objective

To build a **controlled and safe AI assistant** that:

* Avoids irrelevant or harmful responses
* Stays within defined boundaries
* Demonstrates prompt engineering & LLM control

---

## ⚙️ Features

* ✅ Local LLM (no internet required after setup)
* ✅ Domain-restricted responses
* ✅ Prompt engineering with strict rules
* ✅ Chat history memory
* ✅ Keyword-based safety filtering
* ✅ Automatic chat logging

---

## 🧠 Tech Stack

* Python
* LangChain
* Ollama (LLaMA 3 model)

---

## 🏗️ Architecture

```id="ai1"
User Input
    ↓
Keyword Filter (Safety Layer)
    ↓
Prompt Template (Rules + Context)
    ↓
LangChain
    ↓
Ollama (LLM)
    ↓
Response Output
```

---

## 📂 Project Structure

```id="ai2"
AI-Assistant-Ollama/
│
├── app.py
├── README.md
├── requirements.txt
```

---

## ▶️ Installation

### 1️⃣ Install Ollama

```bash id="ai3"
https://ollama.com/download
```

### 2️⃣ Pull Model

```bash id="ai4"
ollama pull llama3
```

### 3️⃣ Install Dependencies

```bash id="ai5"
pip install -r requirements.txt
```

---

## ▶️ Run the Assistant

```bash id="ai6"
python app.py
```

---

## 📡 How It Works

### 🔹 1. User Input

* User enters query

---

### 🔹 2. Safety Filter

* Blocks restricted topics:

  * Politics
  * Medical
  * Illegal activities

---

### 🔹 3. Prompt Engineering (CORE 🔥)

👉 Implementation: 

* Defines:

  * Allowed topics
  * Strict rules
  * Example responses

---

### 🔹 4. LLM Processing

* LangChain sends structured prompt to Ollama

---

### 🔹 5. Response Generation

* Assistant returns controlled output

---

## 📊 Example Usage

| Input          | Output                                 |
| -------------- | -------------------------------------- |
| 2 + 2          | 4                                      |
| 5 km to meters | 5000 meters                            |
| What is ML?    | Machine learning is learning from data |
| Who is PM?     | Restricted response                    |

---

## 🔐 Safety Mechanism

* Keyword filtering
* Prompt-based restriction
* Controlled output format

---

## 💾 Chat Logging

* Conversations saved automatically
* File format:

```id="ai7"
chat_YYYYMMDD_HHMMSS.txt
```

---

## ⚠️ Limitations

* Limited domain knowledge
* Depends on local model performance
* No GUI (CLI-based)

---

## 🚀 Future Enhancements

* 🌐 Web UI (Streamlit / Flask)
* 🧠 Multi-domain support
* 🎙️ Voice assistant integration
* 📊 Analytics dashboard
* 🤖 RAG (Retrieval-Augmented Generation)

---

## 👨‍💻 Author

**BALAJI A D J**
GitHub: https://github.com/adj-balaji

---

## ⭐ Star this repo if you like it!
