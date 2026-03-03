# DESIGN NOTES

### Scalability
Currently, the FAISS index is stored locally on the filesystem. For production scalability, 
this should be migrated to a distributed vector database like Milvus or Pinecone, which 
supports sharding and replication. Additionally, the ingestion process should be offloaded 
to a task queue (e.g., Celery with Redis) to prevent blocking the API during large document 
embeddings. The current implementation loads the entire index into memory on startup, which 
works for small datasets but would need optimization for production scales with millions of 
documents. A chunking strategy should also be implemented to break large documents into 
smaller segments for more precise retrieval.

### Modularity
The codebase follows a service-layer architecture (`app/services/`). This separates business 
logic (embedding, vector search, generation) from the API layer (`main.py`). This makes it 
easier to swap components—for example, replacing the mock LLM with a real API call to 
HuggingFace Inference Endpoints without changing the route handlers. Configuration is 
centralized in `config.py` using pydantic-settings, allowing environment-based configuration 
without code changes. Security is implemented as a FastAPI dependency, making it reusable 
across all endpoints. This modular approach facilitates testing, maintenance, and future 
enhancements.

### Future Improvements
1. **Chunking Strategy:** Implementing recursive character text splitting would improve 
   retrieval precision for large medical guidelines. Currently, entire documents are embedded 
   as single vectors.
2. **Hybrid Search:** Combining semantic search (FAISS) with keyword search (BM25) would 
   improve recall for specific medical terminology that may not embed well.
3. **Security:** API keys should be managed via a robust OAuth2 provider rather than static 
   header validation. Rate limiting should also be added to prevent abuse.
4. **Monitoring:** Add logging and metrics (e.g., Prometheus) to track API performance, 
   error rates, and retrieval quality.
5. **Real Translation:** Replace mock translation with actual neural machine translation 
   (e.g., Helsinki-NLP models or Google Translate API).
6. **Caching:** Implement response caching for repeated queries to reduce embedding 
   computation and improve latency.