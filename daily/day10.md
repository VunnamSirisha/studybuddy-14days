
# Day 10 – Knowledge Base & Semantic Search

## What I Learned

- Vector stores save document chunks and embeddings.
- Chroma stores vectors locally.
- Semantic search retrieves information based on meaning.
- Persist_directory saves the vector database.
- Retrievers return relevant document chunks.
- MMR reduces repetitive search results.

## Five Semantic Search Questions

1. How are large language models trained?
2. What is artificial intelligence?
3. What are machine learning and deep learning?
4. How do AI agents work?
5. What are embeddings in AI?

## Experiment Results

### k Comparison

- k=2: Retrieves up to 2 chunks.
- k=6: Retrieves up to 6 chunks.
- My current database contains 2 chunks, so both return at most 2.

### Normal Search vs MMR

- Normal search focuses on relevance.
- MMR focuses on relevance and diversity.

## Project Task

- Created a Chroma vector store.
- Added document chunks and embeddings.
- Used persist_directory to save the database.
- Implemented build_index().
- Implemented get_retriever().
- Added chroma_db/ to .gitignore.

## Conclusion

Today I learned how to build a knowledge base using Chroma and retrieve document information through semantic search.
