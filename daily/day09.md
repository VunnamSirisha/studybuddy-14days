
# Day 9: Document Chunking and Embeddings

## What I Learned

### 1. Document Chunking
Document chunking divides large documents into smaller pieces called chunks. Smaller chunks make searching and retrieving information easier.

### 2. RecursiveCharacterTextSplitter
I learned how to use LangChain's RecursiveCharacterTextSplitter to divide documents while trying to preserve meaningful text boundaries.

### 3. Chunk Size and Overlap
- Chunk size: Maximum approximate characters in each chunk.
- Chunk overlap: Repeated characters between neighbouring chunks.
- Tested chunk sizes: 300, 1000 and 2000.

### 4. Embeddings
Embeddings convert text into numerical vectors that represent the meaning of sentences.

### 5. Cosine Similarity
Cosine similarity compares two embedding vectors to measure how similar their meanings are.

### 6. Hugging Face Embeddings
Used the sentence-transformers/all-MiniLM-L6-v2 model to generate local text embeddings.

## Experiment Results

### Chunk Size Comparison

| Chunk Size | Number of Chunks | Observation |
|---|---|---|
| 300 | [Enter your result] | Smaller chunks |
| 1000 | [Enter your result] | Balanced chunks |
| 2000 | [Enter your result] | Larger chunks |

### Embedding Experiment

- Total sentences: 6
- Embedding dimensions: 384
- Total unique sentence pairs: 15
- Similarity method: Cosine Similarity

## Project Implementation

Created `studybuddy/kb.py` with:

- `split_docs(docs)` – splits loaded documents into chunks.
- `get_embeddings()` – loads the Hugging Face embedding model.

## My Decision

I selected a chunk size of 1000 characters with 200 characters overlap as my initial configuration because it provides a balance between context and smaller searchable text sections.

## What I Built

- Tested three different chunk sizes.
- Generated embeddings for six sentences.
- Calculated cosine similarity scores.
- Created the StudyBuddy knowledge base module.

## Key Learning

StudyBuddy can use document chunking and embeddings as the foundation for searching information based on meaning rather than exact keyword matches.
