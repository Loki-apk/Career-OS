import os
from langchain_openai import ChatOpenAI

class CareerAgents:
    def __init__(self):
        # Load the key from the .env file
        self.api_key = os.getenv("ACADEMIC_CLOUD_KEY")
        
        if not self.api_key:
            raise ValueError("ACADEMIC_CLOUD_KEY missing in .env file")

        # Initialize the connection to Academic Cloud (GWDG)
        self.llm = ChatOpenAI(
            model="llama-3.3-70b-instruct",
            api_key=self.api_key,
            base_url="https://chat-ai.academiccloud.de/v1",
            temperature=0.1,
        )

    def senior_strategist(self):
        """Returns the LLM instance for the Strategist role."""
        return self.llm

    def latex_architect(self):
        """Returns the LLM instance for the LaTeX Architect role."""
        return self.llm

    def content_writer(self):
        """Returns the LLM instance for the Content Writer role."""
        return self.llm

    def student_ghostwriter(self):
        """Returns the LLM instance for the Cover Letter Writer role."""
        return self.llm
    
    def validator(self):
        """Returns the LLM instance for the JD Validator role."""
        return self.llm