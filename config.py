from dotenv import load_dotenv
import os

load_dotenv()

class Config:

    GROQ_API_KEY = os.getenv("GROQ_API_KEY")

    MODEL_NAME = "llama-3.1-8b-instant"

    PDF_PATH = "data/uet_peshawar.pdf"

    CHROMA_DB_DIR = "chroma_db"

    EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

    CHUNK_SIZE = 700

    CHUNK_OVERLAP = 200

    RETRIEVER_K = 3