from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

from config import Config


class PDFProcessor:

    def __init__(self):

        self.loader = PyPDFLoader(Config.PDF_PATH)

        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size=Config.CHUNK_SIZE,
            chunk_overlap=Config.CHUNK_OVERLAP
        )

    def load_and_split(self):

        documents = self.loader.load()

        chunks = self.splitter.split_documents(documents)
        print("pdf uploaded")

        return chunks