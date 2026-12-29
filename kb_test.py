
from studybuddy.loaders import load_all
from studybuddy.kb import split_docs, get_embeddings

docs = load_all("data")

chunks = split_docs(docs)

print("Total documents:", len(docs))
print("Total chunks:", len(chunks))

print("\nFirst chunk:")
print(chunks[0].page_content[:300])

embeddings = get_embeddings()

vector = embeddings.embed_query(
    "Explain artificial intelligence"
)

print("\nEmbedding dimensions:", len(vector))
print("Knowledge base test successful!")
