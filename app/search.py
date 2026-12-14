import chromadb
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("intfloat/multilingual-e5-base")
collection = chromadb.PersistentClient(path="chroma_db").get_collection("docs")


def search(question, k=5):
    # e5 models expect the "query: " prefix for questions
    emb = model.encode(["query: " + question], normalize_embeddings=True).tolist()
    result = collection.query(query_embeddings=emb, n_results=k)
    return list(zip(result["documents"][0], result["metadatas"][0]))


if __name__ == "__main__":
    q = input("Question: ")
    for doc, meta in search(q):
        print(f"[{meta['file']} - page {meta['page']}]")
        print(doc[:200].replace("\n", " "))
        print()
