
# Day 11 - Retrieval-Augmented Generation (RAG)

## What I Learned

- Difference between closed-book and open-book LLMs.
- Understanding Retrieval-Augmented Generation.
- Retrieving relevant chunks from a Chroma vector database.
- Augmenting prompts with retrieved document context.
- Generating answers grounded in study notes.
- Displaying source filenames and page metadata.
- Handling questions that are not covered in the notes.

## Implementation

Built a RAG chain using LangChain.

Created:
- studybuddy/rag.py
- test_rag.py
- check_retrieval.py

Updated:
- app.py

## StudyBuddy v0.2 Features

- AI Chat
- Explain Topic
- Flashcards
- Summarise My Notes
- Ask My Notes (RAG)

## Testing

- Tested questions about Machine Learning.
- Retrieved relevant document chunks from Chroma.
- Checked source filename and page metadata.
- Tested questions not covered by the notes.
- Verified the "I don't know from these notes" response.

## Technologies Used

- Python
- LangChain
- ChromaDB
- Streamlit
- Groq LLM
- Hugging Face Embeddings

## Outcome

Successfully integrated Retrieval-Augmented Generation into StudyBuddy and developed StudyBuddy v0.2 with an Ask My Notes feature.
