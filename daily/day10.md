# Day 10 – Vector Stores and Retrievers

**Date:** 30/12/2026

## What I learned
- Vector stores and Chroma.
- Semantic search using embeddings.
- Saving vector databases locally.
- Retrievers and the k parameter.
- MMR search for diverse results.

## What I implemented
- Created a Chroma vector database.
- Used HuggingFace embeddings.
- Stored document chunks in `chroma_db/`.
- Implemented `build_index()` and `get_retriever()`.
- Tested semantic search and MMR.

## Testing
- Tested 5 questions.
- Initial database: 2 chunks.
- Updated database: 4 chunks.
- Compared k=2 and k=6.
- Tested similarity search and MMR retriever.

## Result
StudyBuddy can now retrieve relevant document chunks using semantic search and Chroma.

**Day 10 completed!**