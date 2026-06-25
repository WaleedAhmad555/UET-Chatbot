from rag.pdf_loader import PDFProcessor
from rag.vector_store import VectorStoreManager


def main():

    print("Loading PDF...")

    pdf_processor = PDFProcessor()

    chunks = pdf_processor.load_and_split()

    print(f"Total Chunks: {len(chunks)}")

    print("Creating Vector Database...")

    vector_store = VectorStoreManager()

    vector_store.create_vector_store(chunks)

    print("Vector Database Created Successfully")


if __name__ == "__main__":
    main()