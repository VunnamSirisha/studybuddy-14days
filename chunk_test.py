
from langchain_text_splitters import RecursiveCharacterTextSplitter
from studybuddy.loaders import load_all

docs = load_all("data")

if not docs:
    raise ValueError("No documents found in data folder")

print("Total documents:", len(docs))

chunk_sizes = [300, 1000, 2000]

for size in chunk_sizes:

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=size,
        chunk_overlap=200 if size > 200 else 50
    )

    chunks = splitter.split_documents(docs)

    print("\n------------------------------")
    print("CHUNK SIZE:", size)
    print("TOTAL CHUNKS:", len(chunks))
    print("------------------------------")

    for i, chunk in enumerate(chunks[:3], start=1):
        print(f"\nChunk {i}:")
        print(chunk.page_content[:250])
