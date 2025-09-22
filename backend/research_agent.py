from langchain_community.vectorstores import FAISS
from langchain.prompts import PromptTemplate
from langchain_community.llms import HuggingFacePipeline
from transformers import pipeline
import os
from dotenv import load_dotenv

load_dotenv()

class ResearchAgent:
    def __init__(self, vector_store, live_data, hf_model_name="distilbert-base-uncased"):
        self.vector_store = vector_store
        self.live_data = live_data
        # Use Hugging Face Inference API
        hf_api_token = os.getenv('HF_API_TOKEN')
        if not hf_api_token:
            raise ValueError("HF_API_TOKEN not found in .env file")
        self.llm = pipeline(
            task="summarization",
            model="facebook/bart-large-cnn",
            token=hf_api_token,
            framework="pt",
            max_length=200,
            min_length=30
        )
        self.llm = HuggingFacePipeline(pipeline=self.llm)
        # Embeddings (local for simplicity)
        from langchain_community.embeddings import HuggingFaceEmbeddings
        self.embeddings = HuggingFaceEmbeddings(model_name=hf_model_name)
        self.prompt_template = PromptTemplate(
            input_variables=["context", "question"],
            template="Question: {question}\nContext: {context}\n\nSummarize the answer in a concise report with key takeaways and citations."
        )

    def generate_report(self, question):
        context = ""
        citations = []
        if self.vector_store:
            docs = self.vector_store.similarity_search(question, k=3)
            context += "\n".join([doc.page_content for doc in docs])
            citations.extend([f"Document: {doc.metadata.get('source', 'Unknown')}" for doc in docs])

        live_context = "\n".join([f"{item['title']}: {item['content']}" for item in self.live_data])
        context += "\n" + live_context
        citations.extend([f"News: {item['title']} ({item['date']})" for item in self.live_data])

        prompt = self.prompt_template.format(question=question, context=context)
        report = self.llm(prompt)
        
        return f"""
## Report for: {question}
## Key Takeaways
- {report[:100]}...
## Full Summary
{report}
## Citations
- {', '.join(citations)}
"""