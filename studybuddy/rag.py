
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

from studybuddy.llm import get_llm
from studybuddy.kb import get_retriever


retriever = get_retriever()


rag_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """You are StudyBuddy, a study assistant.

Answer using only the provided context.

Rules:
1. Use only the retrieved notes.
2. Never invent facts.
3. If the answer is not available, say:
   I don't know from these notes.
4. Give the source filename.
5. Give the page number if available.
6. If the source is a TXT file without page metadata,
   mention that the page number is unavailable.

Context:
{context}
"""
    ),
    ("human", "{question}")
])


def format_docs(docs):

    if not docs:
        return "No relevant information found."

    formatted = []

    for doc in docs:

        source = doc.metadata.get("source", "Unknown file")
        page = doc.metadata.get("page")

        if page is None:
            page_info = "Page unavailable (TXT file)"
        else:
            page_info = f"Page {page}"

        formatted.append(
            f"Source: {source}\n"
            f"{page_info}\n"
            f"Content: {doc.page_content}"
        )

    return "\n\n".join(formatted)


rag_chain = (
    {
        "context": retriever | format_docs,
        "question": RunnablePassthrough()
    }
    | rag_prompt
    | get_llm()
    | StrOutputParser()
)

def get_relevant_sources(question):

    docs = retriever.invoke(question)

    sources = []

    for doc in docs:

        source = doc.metadata.get("source", "Unknown")
        page = doc.metadata.get("page")

        source_info = {
            "filename": source,
            "page": page
        }

        if source_info not in sources:
            sources.append(source_info)

    return sources

