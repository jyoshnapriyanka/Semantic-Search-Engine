import os
import pandas as pd
import numpy as np
import faiss
from sentence_transformers import SentenceTransformer

DATA_PATH = "dataset.csv"
INDEX_FILE = "faiss_index.bin"
DATA_FILE = "papers.pkl"

print("Loading Transformer Model...")
model = SentenceTransformer("all-MiniLM-L6-v2")

# ---------------------------------------------------
# If index already exists → load it
# ---------------------------------------------------
if os.path.exists(INDEX_FILE) and os.path.exists(DATA_FILE):
    print("Loading saved index and data...")
    df = pd.read_pickle(DATA_FILE)
    index = faiss.read_index(INDEX_FILE)

else:
    print("Building index for first time...")

    # Load dataset
    df = pd.read_csv(DATA_PATH)

    # Use only 10,000 rows for performance
    df = df.sample(10000, random_state=42)

    df = df[["title", "summary", "authors", "category"]].dropna()

    # Combine text
    df["content"] = df["title"] + " " + df["summary"]

    print("Generating embeddings...")

    embeddings = model.encode(
        df["content"].tolist(),
        show_progress_bar=True,
        batch_size=64
    )

    embeddings = np.array(embeddings).astype("float32")

    # Normalize for cosine similarity
    faiss.normalize_L2(embeddings)

    dimension = embeddings.shape[1]
    index = faiss.IndexFlatIP(dimension)  # Cosine similarity
    index.add(embeddings)

    print("Saving index and dataframe...")
    faiss.write_index(index, INDEX_FILE)
    df.to_pickle(DATA_FILE)

    print("Index built and saved successfully!")

print("Semantic Search Engine Ready!")


# ---------------------------------------------------
# Search Function
# ---------------------------------------------------
def semantic_search(query, top_k=5):
    query_embedding = model.encode([query]).astype("float32")
    faiss.normalize_L2(query_embedding)

    distances, indices = index.search(query_embedding, top_k)

    results = df.iloc[indices[0]][
        ["title", "authors", "category", "summary"]
    ].copy()

    results["similarity_score"] = distances[0]

    return results