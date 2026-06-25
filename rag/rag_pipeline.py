from langchain.chains.conversational_retrieval.base import ConversationalRetrievalChain
from langchain.memory import ConversationBufferMemory

from rag.vector_store import VectorStoreManager
from rag.retriever import RetrieverManager
from rag.llm import LLMManager
from rag.prompt import PromptManager


class RAGPipeline:

    def __init__(self):

        self.vector_store = VectorStoreManager().load_vector_store()

        self.retriever = RetrieverManager(
            self.vector_store
        ).get_retriever()

        self.llm = LLMManager().get_llm()

        self.memory = ConversationBufferMemory(
            memory_key="chat_history",
            return_messages=True
        )

        self.prompt = PromptManager.get_prompt()

        self.chain = ConversationalRetrievalChain.from_llm(
            llm=self.llm,
            retriever=self.retriever,
            memory=self.memory,
            combine_docs_chain_kwargs={
                "prompt": self.prompt
            }
        )

    def ask_question(self, question):

        response = self.chain.invoke({
            "question": question
        })
        "answer processed" 
        return response["answer"]