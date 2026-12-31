
from studybuddy.kb import get_retriever

retriever = get_retriever()

question = "What is machine learning?"

docs = retriever.invoke(question)

print("\nRETRIEVED DOCUMENTS")
print("=" * 50)

if not docs:
    print("No documents retrieved.")

for i, doc in enumerate(docs, 1):
    print(f"\nChunk {i}")
    print("Filename:", doc.metadata.get("source"))
    print("Page:", doc.metadata.get("page"))
    print("Content:", doc.page_content[:500])
