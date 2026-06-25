from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

from config import Config


class VectorStoreManager:

    def __init__(self):

        self.embeddings = HuggingFaceEmbeddings(
            model_name=Config.EMBEDDING_MODEL
        )

    def create_vector_store(self, chunks):

        vector_store = Chroma.from_documents(
            documents=chunks,
            embedding=self.embeddings,
            persist_directory=Config.CHROMA_DB_DIR
        )

        return vector_store

    def load_vector_store(self):

        vector_store = Chroma(
            persist_directory=Config.CHROMA_DB_DIR,
            embedding_function=self.embeddings
        )

        return vector_store