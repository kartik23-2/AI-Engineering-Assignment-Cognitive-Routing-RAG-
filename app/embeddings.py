from app.config import HF_TOKEN
from sentence_transformers import SentenceTransformer


class EmbeddingModel:
    def __init__(self):
        model_kwargs = {}

        if HF_TOKEN:
            model_kwargs["token"] = HF_TOKEN

        self.model = SentenceTransformer("all-MiniLM-L6-v2", **model_kwargs)

    def embed(self, text: str):
        return self.model.encode(text).tolist()
