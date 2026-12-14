from pathlib import Path

import chromadb
from pypdf import PdfReader
from sentence_transformers import SentenceTransformer

DATA_DIR = Path("data")
CHUNK_SIZE = 1000   # characters per chunk
OVERLAP = 150       # characters shared between neighbouring chunks

model = SentenceTransformer("intfloat/multilingual-e5-base")
client = chromadb.PersistentClient(path="chroma_db")
collection = client.get_or_create_collection("docs")


def chunk_text(text, size=CHUNK_SIZE, overlap=OVERLAP):
    chunks, start = [], 0
    while start < len(text):
        chunks.append(text[start:start + size])
        start += size - overlap
    return chunks


ids, docs, metas = [], [], []
for pdf_path in DATA_DIR.glob("*.pdf"):
    reader = PdfReader(pdf_path)
    for page_num, page in enumerate(reader.pages, start=1):
        text = (page.extract_text() or "").strip()
        for j, chunk in enumerate(chunk_text(text)):
            if not chunk.strip():
                continue
            ids.append(f"{pdf_path.stem}-{page_num}-{j}")
            docs.append(chunk)
            metas.append({"file": pdf_path.name, "page": page_num})

if not docs:
    raise SystemExit("No text found. Put text-based PDFs in the data/ folder.")

# e5 models expect the "passage: " prefix for documents
embeddings = model.encode(
    ["passage: " + d for d in docs],
    normalize_embeddings=True,
    show_progress_bar=True,
)

collection.upsert(
    ids=ids,
    documents=docs,
    metadatas=metas,
    embeddings=embeddings.tolist(),
)
print(f"Indexed {len(docs)} chunks from {len(set(m['file'] for m in metas))} files")
