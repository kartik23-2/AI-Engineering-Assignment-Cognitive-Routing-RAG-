import chromadb

from app.personas import BOT_PERSONAS
from app.embeddings import EmbeddingModel


class PersonaVectorStore:
    def __init__(self):
        self.client = chromadb.Client()
        self.collection = self.client.create_collection(
            name="bot_personas"
        )

        self.embedding_model = EmbeddingModel()

        self._store_personas()

    def _store_personas(self):
        for bot_id, data in BOT_PERSONAS.items():
            embedding = self.embedding_model.embed(data["persona"])

            self.collection.add(
                ids=[bot_id],
                documents=[data["persona"]],
                embeddings=[embedding]
            )

    def query(self, text: str, n_results: int = 3):
        embedding = self.embedding_model.embed(text)

        results = self.collection.query(
            query_embeddings=[embedding],
            n_results=n_results
        )

        return results
