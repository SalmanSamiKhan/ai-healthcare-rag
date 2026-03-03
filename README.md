# AI Healthcare RAG System

## Healthcare Knowledge Assistant

## Table of Contents

1. [Overview](#overview)
2. [System Requirements](#system-requirements)
3. [Project Structure](#project-structure)
4. [Setup Instructions](#setup-instructions)
5. [API Endpoints](#api-endpoints)
6. [Authentication](#authentication)
7. [Docker Deployment](#docker-deployment)
8. [Testing](#testing)
9.  [Dependencies](#dependencies)
10. [Troubleshooting](#troubleshooting)
11. [Contact](#contact)

---

## Overview

This project implements a bilingual (English/Japanese) Retrieval-Augmented Generation (RAG) backend for healthcare guidelines. It utilizes FastAPI, FAISS for vector storage, and multilingual sentence-transformers for embedding. The system ingests documents in either language and responds to queries in both English and Japanese.

**Key Features:**
- Bilingual document ingestion (English & Japanese)
- Multilingual semantic search using FAISS
- Mock LLM response generation with retrieved context
- Optional translation toggle for output language
- API key authentication for security
- Docker containerization for deployment
- GitHub Actions CI/CD pipeline

---

## System Requirements

| Requirement | Specification |
| :--- | :--- |
| **Python** | 3.11 or 3.12 (Python 3.14 not supported) |
| **RAM** | 8GB minimum (16GB recommended) |
| **Storage** | 2GB for model cache |
| **Operating System** | Linux/macOS/Windows |
| **GPU** | Optional (CPU-only implementation) |

---

## Project Structure

```
ai-healthcare-rag/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI entry point
│   ├── config.py            # Settings & API Keys
│   ├── security.py          # API Key dependency
│   └── services/
│       ├── __init__.py
│       ├── embedding.py     # Sentence Transformers logic
│       ├── vector_store.py  # FAISS logic
│       ├── generator.py     # Mock LLM logic
│       └── translator.py    # Mock Translation logic
├── tests/
│   └── test_api.py
├── .github/
│   └── workflows/
│       └── ci.yml
├── Dockerfile
├── requirements.txt
├── README.md
└── sample_data/
    ├── en_diabetes.txt
    ├── en_hypertension.txt
    ├── en_statins.txt
    ├── ja_diabetes.txt
    ├── ja_hypertension.txt
    └── ja_statins.txt
```

---

## Setup Instructions

### 1. Install uv (Python Package Manager)
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### 2. Create Virtual Environment with Python 3.11
```bash
uv python install 3.11
uv venv --python 3.11
source .venv/bin/activate  # Linux/macOS
# OR
.venv\Scripts\activate     # Windows
```

### 3. Install Dependencies
```bash
uv pip install -r requirements.txt
```

### 4. Run the Server
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### 5. Access API Documentation
Open browser: `http://localhost:8000/docs`

---

## API Endpoints

### POST /ingest
Upload a `.txt` document for ingestion.

| Parameter | Type | Required | Description |
| :--- | :--- | :--- | :--- |
| `file` | multipart/form-data | Yes | `.txt` file (English or Japanese) |
| `X-API-Key` | header | Yes | Authentication key |

**Example Request:**
```bash
curl -X POST "http://localhost:8000/ingest" \
  -H "X-API-Key: test-secret-key" \
  -F "file=@sample_data/en_diabetes.txt"
```

**Example Response:**
```json
{
  "status": "success",
  "language_detected": "en",
  "filename": "en_diabetes.txt"
}
```

---

### POST /retrieve
Query the vector store for relevant documents.

| Parameter | Type | Required | Description |
| :--- | :--- | :--- | :--- |
| `query` | string | Yes | Search query (EN or JA) |
| `X-API-Key` | header | Yes | Authentication key |

**Example Request:**
```bash
curl -X POST "http://localhost:8000/retrieve" \
  -H "X-API-Key: test-secret-key" \
  -H "Content-Type: application/json" \
  -d '{"query": "What are the recommendations for Type 2 diabetes?"}'
```

**Example Response:**
```json
{
  "query": "What are the recommendations for Type 2 diabetes?",
  "language": "en",
  "results": [
    {"content": "...", "score": 12.01, "language": "en"},
    {"content": "...", "score": 13.90, "language": "ja"},
    {"content": "...", "score": 21.34, "language": "ja"}
  ]
}
```

---

### POST /generate
Generate a mock LLM response with retrieved context.

| Parameter | Type | Required | Description |
| :--- | :--- | :--- | :--- |
| `query` | string | Yes | Search query (EN or JA) |
| `output_language` | string | No | "en" or "ja" for translation toggle |
| `X-API-Key` | header | Yes | Authentication key |

**Example Request:**
```bash
curl -X POST "http://localhost:8000/generate" \
  -H "X-API-Key: test-secret-key" \
  -H "Content-Type: application/json" \
  -d '{"query": "What are the recommendations for Type 2 diabetes?", "output_language": "en"}'
```

**Example Response:**
```json
{
  "response": "Based on the retrieved medical guidelines:\n\n...",
  "language": "en"
}
```

---

## Authentication

All API endpoints require an `X-API-Key` header for authentication.

| Setting | Value |
| :--- | :--- |
| **Default API Key** | `test-secret-key` |
| **Header Name** | `X-API-Key` |
| **Location** | `app/config.py` |

**To change the API key:**
1. Set `API_KEY` environment variable, OR
2. Edit `app/config.py`

**Security Implementation:**
- API key validation via FastAPI dependency
- Returns 401 Unauthorized for invalid/missing keys
- Configurable via environment variables

---

## Docker Deployment

### Build Image
```bash
docker build -t ai-healthcare-rag .
```

### Run Container
```bash
docker run -p 8000:8000 -v $(pwd)/data:/app/data ai-healthcare-rag
```

### Dockerfile Highlights
- Python 3.11-slim base image
- Multi-stage build for smaller image size
- FAISS index persistence via volume mount
- Health check endpoint configured

---

## Testing

### Test Ingestion (English)
```bash
curl -X POST "http://localhost:8000/ingest" \
  -H "X-API-Key: test-secret-key" \
  -F "file=@sample_data/en_diabetes.txt"
```

### Test Ingestion (Japanese)
```bash
curl -X POST "http://localhost:8000/ingest" \
  -H "X-API-Key: test-secret-key" \
  -F "file=@sample_data/ja_diabetes.txt"
```

### Test Retrieval (English Query)
```bash
curl -X POST "http://localhost:8000/retrieve" \
  -H "X-API-Key: test-secret-key" \
  -H "Content-Type: application/json" \
  -d '{"query": "What are the diabetes recommendations?"}'
```

### Test Retrieval (Japanese Query)
```bash
curl -X POST "http://localhost:8000/retrieve" \
  -H "X-API-Key: test-secret-key" \
  -H "Content-Type: application/json" \
  -d '{"query": "糖尿病の推奨事項は何ですか？"}'
```

### Test Generation (with Translation)
```bash
curl -X POST "http://localhost:8000/generate" \
  -H "X-API-Key: test-secret-key" \
  -H "Content-Type: application/json" \
  -d '{"query": "What are the statin recommendations?", "output_language": "ja"}'
```

---

## Dependencies

| Package | Version | Purpose |
| :--- | :--- | :--- |
| fastapi | 0.109.0 | API framework |
| uvicorn | 0.27.0 | ASGI server |
| sentence-transformers | 2.5.1 | Multilingual embeddings |
| faiss-cpu | 1.12.0 | Vector search |
| torch | 2.2.0 | Deep learning backend |
| langdetect | 1.0.9 | Language detection |
| pydantic | 2.5.3 | Data validation |
| pydantic-settings | 2.1.0 | Environment configuration |
| python-multipart | 0.0.6 | File upload handling |
| click | 8.1.7 | CLI dependency (uvicorn) |
| h11 | 0.14.0 | HTTP/1.1 protocol (uvicorn) |

**Note:** Transitive dependencies (click, h11) are explicitly listed to ensure complete installation.

---

## Troubleshooting

### Missing Module Error
If you encounter `ModuleNotFoundError`:
```bash
uv pip install -r requirements.txt --force-reinstall
```

### PyTorch Compatibility Error
If you encounter `AttributeError: module 'torch.utils._pytree'`:
- Ensure `sentence-transformers>=2.5.0` and `torch>=2.2.0`

### CUDA Error
This implementation uses CPU-only PyTorch for maximum portability. GPU acceleration can be enabled by installing CUDA-compatible PyTorch:
```bash
pip install torch --index-url https://download.pytorch.org/whl/cu118
```

### Python Version Error
If you encounter `pydantic-core` build errors:
- Use Python 3.11 or 3.12 (Python 3.14 not supported)

### FAISS Index Not Found
The index is created automatically after the first successful `/ingest` call. Files generated:
- `faiss.index` - Vector index
- `docs.pkl` - Document metadata

---


## Contact

Salman Sami Khan  
**Email:** salmansamiikhan@gmail.com  
**GitHub:** https://github.com/SalmanSamiKhan  
**LinkedIn:** https://linkedin.com/in/salmansamiikhan

---