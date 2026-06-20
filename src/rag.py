from pathlib import Path

from langchain_text_splitters import RecursiveCharacterTextSplitter
from sentence_transformers import SentenceTransformer
import chromadb


class RAGPipeline:

    def __init__(self):

        # Embedding model
        self.embedder = SentenceTransformer(
            "all-MiniLM-L6-v2"
        )

        # Chroma database
        self.client = chromadb.PersistentClient(
            path="./chroma_db"
        )

        self.collection = self.client.get_or_create_collection(
            name="support_kb"
        )

    def ingest_documents(self):

        splitter = RecursiveCharacterTextSplitter(
            chunk_size=500,
            chunk_overlap=50
        )

        data_folder = Path("data")

        for file in data_folder.iterdir():

            if file.suffix.lower() not in [".txt", ".md"]:
                continue

            print(f"Processing: {file.name}")

            try:
                text = file.read_text(
                    encoding="utf-8"
                )
            except Exception as e:
                print(f"Error reading {file.name}: {e}")
                continue

            chunks = splitter.split_text(text)

            for idx, chunk in enumerate(chunks):

                embedding = self.embedder.encode(
                    chunk
                ).tolist()

                self.collection.add(
                    ids=[
                        f"{file.stem}_{idx}"
                    ],
                    embeddings=[
                        embedding
                    ],
                    documents=[
                        chunk
                    ],
                    metadatas=[
                        {
                            "source": file.name,
                            "chunk": idx
                        }
                    ]
                )

        print("\nDocuments indexed successfully!")

    def retrieve(self, query, k=3):

        query_embedding = self.embedder.encode(
            query
        ).tolist()

        results = self.collection.query(
            query_embeddings=[
                query_embedding
            ],
            n_results=k
        )

        return results


if __name__ == "__main__":

    rag = RAGPipeline()

    # Comment this line after first run
    rag.ingest_documents()

    query = "API authentication error"

    results = rag.retrieve(
        query=query,
        k=3
    )

    print("\nQUERY:")
    print(query)

    print("\nTOP RESULTS:")

    for i, doc in enumerate(results["documents"][0]):

        source = results["metadatas"][0][i]["source"]

        print("\n----------------------------")
        print(f"Result #{i+1}")
        print(f"Source: {source}")
        print(doc[:300])