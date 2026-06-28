# RAG Document Assistant

## Overview

A FastAPI-based Retrieval-Augmented Generation (RAG) application that allows users to upload PDF documents and ask questions about them using Google's Gemini API.

## Features

- PDF Upload
- Text Extraction
- Text Chunking
- Embedding Generation
- ChromaDB Vector Storage
- Gemini-powered Question Answering
- Source References
- Chat History
- Health Check API
- Docker Support

## Tech Stack

- Python
- FastAPI
- ChromaDB
- Sentence Transformers
- Google Gemini
- PyMuPDF

## Installation

```bash
pip install -r requirements.txt
uvicorn app:app --reload
```

## API Endpoints

- POST /upload
- POST /chat
- GET /chat/history/{document_id}
- GET /health

## Future Improvements

- Authentication
- Multi-document search
- Streaming responses
- User accounts