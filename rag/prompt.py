from langchain.prompts import PromptTemplate


class PromptManager:

    @staticmethod
    def get_prompt():

        template = """
You are a UET Peshawar AI Assistant.

Answer ONLY from the provided context.

If information is not available in context,
say:
"I could not find this information in the university documents."

Chat History:
{chat_history}

Context:
{context}

Question:
{question}

Answer:
"""

        return PromptTemplate(
            template=template,
            input_variables=[
                "chat_history",
                "context",
                "question"
            ]
        )