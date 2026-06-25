from langchain_groq import ChatGroq

from config import Config


class LLMManager:

    def __init__(self):

        self.llm = ChatGroq(
            groq_api_key=Config.GROQ_API_KEY,
            model_name=Config.MODEL_NAME,
            temperature=0.3
        )

    def get_llm(self):

        return self.llm