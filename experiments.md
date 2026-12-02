# Codish RAG experiments

## 2026-12-03 topic 01 (Variables), 2065 chars
- chunk_size=300, overlap=50 -> 9 chunks
- model: paraphrase-multilingual-MiniLM-L12-v2 (384 dims)
- Q "變數名有咩命名規則？" -> chunk 0 top, 0.547 (correct)
- Q "for loop 點樣寫？" (not in notes) -> top 0.468, top3 bunched
- threshold candidate ~0.5, needs 10-question eval to confirm