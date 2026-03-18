import chromadb
from chromadb.utils import embedding_functions
from sentence_transformers import SentenceTransformer
import os

# Initialize Sentence Transformer model
model = SentenceTransformer('all-MiniLM-L6-v2')

class RagService:
    def __init__(self):
        # Persistent storage for ChromaDB
        db_path = os.path.join(os.getcwd(), "chroma_db")
        self.client = chromadb.PersistentClient(path=db_path)
        
        # Define embedding function using sentence-transformers
        self.embedding_fn = embedding_functions.SentenceTransformerEmbeddingFunction(model_name="all-MiniLM-L6-v2")
        
        # Get or create collection
        self.collection = self.client.get_or_create_collection(
            name="runbooks",
            embedding_function=self.embedding_fn
        )

    def add_runbook(self, runbook_id: int, title: str, description: str, steps: list):
        # Combine fields for better search context
        steps_str = "\n".join(steps) if isinstance(steps, list) else str(steps)
        content = f"Title: {title}\nDescription: {description}\nSteps: {steps_str}"
        
        self.collection.add(
            documents=[content],
            metadatas=[{"runbook_id": runbook_id, "title": title}],
            ids=[str(runbook_id)]
        )

    def search_runbook(self, query: str):
        results = self.collection.query(
            query_texts=[query],
            n_results=1
        )
        
        if results['metadatas'] and results['metadatas'][0]:
            return results['metadatas'][0][0]['runbook_id']
        return None

rag_service = RagService()
