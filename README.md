Arabic RAG Chatbot 🤖

An AI-powered Arabic chatbot built using Retrieval-Augmented Generation (RAG). The project combines semantic search with Google’s Gemini model to support context-aware responses based on retrieved information.

🚀 Project Overview

This project aims to build an intelligent chatbot that retrieves relevant information from a knowledge base and uses a Large Language Model (LLM) to generate helpful responses.

🛠️ Technologies Used

* Python – Core programming language.
* Retrieval-Augmented Generation (RAG) – Combines retrieval and text generation.
* ChromaDB – Vector database for storing and searching embeddings.
* Multilingual E5 – Embedding model for semantic search.
* Google Gemini API – AI-powered response generation.
* FastAPI – Backend API framework.

⚙️ Project Structure

arabic-rag-chatbot/
│
├── app/
│   ├── config.py
│   ├── env.example
│   ├── ingest.py
│   ├── search.py
│   └── test_gemini.py
│
├── .gitignore
└── README.md

✨ Key Components

* Document ingestion and processing.
* Text embedding and vector storage.
* Semantic similarity search.
* Context retrieval using ChromaDB.
* Response generation using Google Gemini.

🔐 Environment Variables

The project uses environment variables to protect sensitive API credentials.

Create a .env file and configure your Gemini API key:

GEMINI_API_KEY=your_api_key_here

Important: Never upload your .env file or expose your API keys on GitHub.

🎯 Project Goal

To explore practical applications of Artificial Intelligence, Large Language Models, semantic search, and Retrieval-Augmented Generation in building intelligent Arabic conversational systems.

👨‍💻 Author

Abdallah Ateya

GitHub: Abdallahatieh
