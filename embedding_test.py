
import numpy as np
from langchain_huggingface import HuggingFaceEmbeddings

sentences = [
    "I love dogs",
    "Puppies are great",
    "Dogs are wonderful pets",
    "Tax filing deadline",
    "Stock market prices are changing",
    "I enjoy playing cricket"
]

print("Loading embedding model...")

emb = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

vectors = emb.embed_documents(sentences)

print("\nTotal sentences:", len(sentences))
print("Embedding dimensions:", len(vectors[0]))

for i, sentence in enumerate(sentences):
    print(f"\nSentence {i + 1}: {sentence}")
    print("First 5 numbers:", vectors[i][:5])
