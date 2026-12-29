# Day 9 – Text Splitting and Embeddings

## What I learned
- Why documents are divided into smaller chunks.
- How RecursiveCharacterTextSplitter works.
- Chunk size and overlap.
- How embeddings convert text into numerical vectors.
- Cosine similarity measures the similarity between two text embeddings.
- Hugging Face provides free local embedding models.

## Practical experiment

Tested three chunk sizes:
- 300 characters
- 1000 characters
- 2000 characters

Chosen chunk size: 1000 characters.

Reason: It provides a balance between meaningful context and manageable chunk sizes.

## Embedding experiment

Model: sentence-transformers/all-MiniLM-L6-v2

Embedding dimensions: 384

Total sentences: 6

Total similarity comparisons: 15

### Interesting similarity scores

| Sentence pair | Similarity |
|---|---:|
| AI and Machine Learning | 0.6760 |
| AI and Complex Problems | 0.6630 |
| AI and Cricket | 0.1501 |
| AI and Sunny Weather | -0.0589 |
| Cricket and Cooking | 0.4038 |

## Project implementation

Created `studybuddy/kb.py` with:
- split_docs(docs)
- get_embeddings()

## Day 9 outcome

Successfully split documents into chunks and generated numerical embeddings using Hugging Face. Calculated cosine similarity to compare sentence meanings.

**Status: Day 9 Completed!**