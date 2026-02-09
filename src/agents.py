import os
from langchain_groq import ChatGroq

class CareerAgents:
    def __init__(self):
        self.api_key = os.getenv("GROQ_API_KEY")
        
        if not self.api_key:
            raise ValueError("GROQ_API_KEY missing in .env file")

        # Main LLM for analysis and writing
        self.llm = ChatGroq(
            api_key=self.api_key, 
            model="llama-3.3-70b-versatile", 
            temperature=0.1
        )

    def senior_strategist(self):
        return self.llm

    def latex_architect(self):
        return self.llm

    def content_writer(self):
        return self.llm

    def student_ghostwriter(self):
        return self.llm